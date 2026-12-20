---
name: gpui-liquid-glass
description: 在 GPUI（gpui / gpui-pre）应用里加"液态玻璃"：胶囊输入框、浮动面板、折射/色散/边缘高光。用在不 fork 框架、只替换 D3D11 渲染器的场景，或需要诊断玻璃不变形/发灰/暗块/内容被盖住的问题时。
---

# 在 GPUI 里做液态玻璃

给 GPUI 应用加"真的会折射"的玻璃。核心是：**元素层拿不到自己下方的帧，所以玻璃必须由渲染器做**；
而 **GPUI 的渲染器是独立 crate，可以用 `[patch.crates-io]` 换掉，不必 fork gpui**。

## 先做这个判断

| 情况 | 路线 |
| --- | --- |
| 能改 `gpui-pre-d3d11`，不能改 gpui 本尊 | **路线 B（本文主线）**：元素画哨兵 quad，渲染器认出来跑玻璃 pass |
| 能 fork gpui 的 `Scene` | 路线 A：加 `Primitive::LiquidGlass`，z 序天然正确，但每次升级要 rebase 两个 crate |
| 不需要真实背景 | 别做玻璃；直接半透明 + 模糊贴图即可（`canvas()` 足够） |

先验证 Cargo 机制再写代码：

```powershell
cargo metadata --format-version 1 --config 'patch.crates-io.gpui-pre-d3d11.path="vendor/gpui-pre-d3d11"' |
  Select-String 'gpui-pre-d3d11'
# 期望看到 path+file:///…/vendor/gpui-pre-d3d11，锁文件里该包没有 source/checksum
```

## 路线 B 的四个部件

1. **`glass-core`（纯数据 crate，两侧共用）**：`GlassMaterial`、`PanelRecord`、
   进程级注册表（`register` / `take_panels` / `lookup`）、`SENTINEL_ALPHA = 1.0/255.0`。
   不依赖 gpui、不依赖 GPU —— 这样元素侧和渲染器侧能各自编译。
2. **`gpui-glass`（元素）**：用 `canvas()` 而不是手写 `Element`，paint 阶段两件事：
   把面板（设备像素包围盒、半径、材质）登记进注册表；画一个 **alpha=1/255 的黑色直角 quad** 当哨兵。
3. **vendor 的渲染器**：`render()` 里取注册表（并且缓存上一帧，供 `render_to_image` 重放），
   在 `PrimitiveBatch::Quads` 里逐 quad 匹配哨兵 → 画到它之前的位置 → 跑玻璃 pass → 跳过哨兵本身。
4. **玻璃 pass**：`CopyResource` 抓背景副本 → 1/4 分辨率 4x4 盒式降采样 → 9 tap 可分离高斯横竖两趟 →
   SDF 合成（折射位移 + 逐通道色散 + 亮度范围重映射 + 饱和度 + 边缘高光 + 内圈暗线）。

着色器**别依赖 fxc/Windows SDK**：在 vendor 的 `build.rs` 里 `LoadLibrary` `d3dcompiler_47.dll` 取
`D3DCompile` 直接编（SM 5.0），上游那 16 个 `.cso` 用 `GPUI_SHADERS_DIR` 指过去即可。

## 七条不变量（违反了就会出玄学 bug）

1. **哨兵 alpha = 1/255**。全透明会被 `insert_quad` 丢弃；完全不透明会进 opaque 预通道、破坏 z 序。
2. **有玻璃的帧跳过 opaque 预通道**（`draw_opaque_quads`），否则内容被提前画进背景副本、再被玻璃糊掉。
3. **匹配哨兵要"包围盒 + 颜色"双重条件**。只按包围盒会把同尺寸的描边 div、内容容器也认成玻璃 ——
   一帧画好几次，最后一次盖住内容。`Background` 实现了 `Eq`，直接和 `solid_background(hsla(0,0,0,1/255))` 比较。
4. **自绘 pass 用完 slot 0 必须还原**。渲染器把 `global_params_buffer` 绑在 VS/PS slot 0、
   `batch_params_buffer` 在 VS slot 1；解绑或覆盖 slot 0 会让玻璃之后的每个图元读到全零（整片变黑）。
5. **sprite 在同 order 下排在 quad 之后**。背景若是图片（`img()`），要让它成为帧里第一个图元
   （去掉全窗口根背景色块），否则玻璃采样时它还没画，背景是黑的。
6. **`rounded_full()` 会丢中心**。圆角半径等于半边长时，GPUI 拆块后中心那块不画，露出方形洞。
   圆形/药丸形的底一律用 `canvas` + `PathBuilder` 画路径；图标也别用字形（缺字形会画 notdef 方块）。
7. **跳过 opaque 预通道时，必须让普通通道自己画不透明矩形**。上游 quad 顶点着色器里有
   `if (is_opaque_rectangle(quad)) return CULLED;` —— 普通不透明矩形**只能**由预通道绘制。
   所以「有玻璃就跳过预通道」会让窗口底色/面板/卡片整片消失，只剩清屏色。
   做法：`GlobalParams` 里那个空闲的 `uint2 global_pad` 拆成 `glass_mode + pad`，
   把剔除条件改成 `glass_mode == 0u && is_opaque_rectangle(quad)`，再由 vendor 的 `build.rs`
   自己编 `quad_vs.cso` 覆盖上游预编译的那份（上游 `.cso` 里没有这个分支）。

## 参数从哪来

照抄 **MasterKPG/rust-glass** 的 `crates/rust-glass/src/material.rs`（这是"苹果味"的真值）：

| | REGULAR | CLEAR | THICK |
| --- | --- | --- | --- |
| refraction / depth | 17 / 13 | 24 / 18 | 34 / 26 |
| outer_refraction / depth | 3 / 4 | 4 / 4 | 4 / 5 |
| blur | 4.2 | 0.5 | 11 |
| light_range | (0.62, 1.0) | (0.10, 1.0) | (0.68, 1.0) |
| saturation | 1.45 | 1.25 | 1.6 |
| rim / rim_base / dark_edge | 0.75 / 0.34 / 0.22 | 0.85 | 0.75 |

三条决定观感：

1. **亮度范围重映射**：`c = lo + c*(hi-lo)`，浅色玻璃把背景抬到 0.62..1.0 —— 这是"通透"的来源，
   不是加一个常数（那样整片会推成 50% 灰）。
2. **边缘比本体清楚**：rim 附近用锐利背景，内部才用模糊层。
3. **内弯与外弯方向相反**，剖面是四分之一圆 `1-sqrt(1-u²)`，不是 `(1-t)²`。

另外：`opacity` 会**缩放整个光学效果**（`lo = face_lo*op`、饱和度插值、tint 混色），
漏传它等于玻璃几乎不存在。

## 验证循环（不要靠肉眼猜）

1. 给 demo 加 `--capture path.png`：`Window::render_to_image()` 写 PNG 后退出（需要 gpui 的 `test-support`）。
   这条路不受窗口最小化影响，一次迭代 ~40 秒。
2. **关闭玻璃必须与上游逐字节一致**：用同一份代码分别以 stock / patched 渲染器构建，各出一张 `GLASS=0` 的图，
   逐像素比（实测 0 差异才算过）。
3. 参数全走环境变量（`GLASS_OPACITY`/`GLASS_BLUR`/…），改参数不重编。
4. 需要看内部时加调试模式：直接输出 `t_backdrop`/`t_blur`、把 cbuffer 值编码成颜色、把命中次数写进文件。
   **别用 eprintln 排查渲染问题** —— stderr 可能被管道吞掉，写文件更可靠。

## 症状 → 修法

| 症状 | 先查 |
| --- | --- |
| 玻璃之后整片黑/内容消失 | pass 是否动过 VS/PS slot 0 且没还原 |
| 玻璃几乎看不见 | `opacity` 是否真的传进 cbuffer；亮度范围是否写成压暗 |
| 没有折射 | refraction/depth 的比例（要"陡"：17px 压在 13px 里）；内部是否被过度模糊盖住 |
| 发灰、沉闷 | 自适应项是否写成加法；light_range 是否方向反了 |
| 一帧多次绘制、内容被盖 | 哨兵匹配是否只有包围盒条件 |
| 圆形控件有方形暗块 | 是否用了 `rounded_full()` |
| 背景没被折射 | 背景是不是 sprite（`img()`）且排在玻璃之后 |
| 无窗口截图里没有玻璃 | 注册表是否被上一帧取空、渲染器有没有缓存 |
| **有玻璃的帧整窗只剩清屏色/白** | 见不变量 7：不透明矩形被 `quad_vertex` 剔除。桌面图是 sprite 所以看不出来，实色底/产品窗口必定踩 |
| **投影怎么调都看不见** | 先确认背景不是近黑（`5,5,5` 上叠黑影等于没有）。用「浅底截图」或逐像素数值对比判定，别靠肉眼 |
| 实色底上参数改了没反应 | 高 `face_lo` + 高 `opacity` 会把内部压到窄区间并饱和（白底全 255）。换 `regular` 预设或降 `opacity` 再调 |
| 加了 mip 后边缘发黑 | `GenerateMips` 没生效（格式不支持 MIP_AUTOGEN 或漏了 `D3D11_RESOURCE_MISC_GENERATE_MIPS`）。用一个「只输出 `sample_wide` 结果」的诊断视图判定，黑的就是 mip 没建起来 |

## 交付前检查

- [ ] `GLASS=0` 与 stock 渲染器逐像素一致（有截图或哈希）
- [ ] 哨兵契约：每帧注册数 == 命中数，不等就报错而不是静默
- [ ] 材质参数有来源（抄 rust-glass 的 preset，不是手感）
- [ ] 关掉玻璃的路径不执行任何玻璃代码（性能与正确性都要）
- [ ] 已知欠账写进交接文档：多窗口、活桌面背景、投影/light_spill/mip 链
