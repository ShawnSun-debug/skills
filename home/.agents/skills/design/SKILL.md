---
name: design
description: "Design and build visual work, and judge the feel of an interface: web pages, prototypes, slide decks, infographics, UI mockups, landing pages, portfolios, and Apple-style (iOS/macOS, HIG, liquid glass) interfaces, plus UI polish passes, native-feeling mobile/PWA details, browser-based design QA, and design-system exploration. Use for: 设计, 做原型, 做个好看的, 做个页面, UI, PPT, 幻灯片, 信息图, Apple 风格, 苹果风, HIG, mockup, 落地页, 作品集, 反模板, design, prototype, landing page, portfolio, redesign, slide deck, UI polish, native feel, Apple-style UI."
---

# /design — 设计任务统一入口（结合体 · 骨架固定加载）

**六个成员。三个的骨架固定生效（下节一），三个按需分诊（下节二）。**

骨架已内联在本文件里 —— 加载 `/design` 就拿到全部固定口径，**不需要额外读文件**。成员**全文**在需要细节时按下钻表读（节五）。

---

# 一、固定加载骨架

## 骨架 A · `huashu-design` 的流程硬门（**必须每次生效**）

> 全文 582 行：`../../design-parts/huashu-design/SKILL.md`。**骨架管流程纪律，全文管执行细节** —— 一旦要动手产出，必须读全文与其 `references\`。

**A1 · 核心原则 #0：事实验证先于假设（优先级最高，凌驾所有其他流程）**
任何涉及具体产品/技术/事件/人物的**存在性、发布状态、版本号、规格参数**的断言，**第一步必须联网搜索验证**，禁止凭训练语料断言。触发条件：不熟悉的具体产品名；2024 年及之后的时间线/版本；你内心冒出"我记得好像是…""应该还没发布"。硬流程：搜 → 读 1-3 条权威结果确认 → 写入项目的 `product-facts.md` → 搜不到就问用户。**这条优先于"问 clarifying questions"**（事实错了问什么都歪）。禁止句式：❌"我记得 X 还没发布" ❌"X 目前是 vN 版本" ❌"据我所知 X 的规格是…"。

**A2 · 🔴 三方向硬门（100%，无关风格参考有无）**
**任何会产出新视觉设计的任务，无一例外** —— 需求模糊触发、需求清晰也触发、**用户指定了风格（"Apple 宣传片风格""Stripe 那种感觉"）同样触发**、给了品牌名/资产**同样触发**。做任何设计前，**必须先提供三个差异化方向（含真实初稿）给用户选**，用户选定后才进入执行。
- **为什么指定风格也不豁免**：「Apple 风格」是一个**语境**不是一个设计 —— 深空暗场 / 大白底衬线 / 产品色沉浸都是合法诠释。**风格词收窄解释空间，不转移选择权。**
- **唯一豁免仅三种**（且都要在 `direction-approved.md` 落档原话/理由）：① 用户**本次会话明说**跳过（"不用出三版""直接做""就按上次那个方向"）；② **已选定方向后的迭代**（同项目内改稿、加镜、换素材）；③ **非设计的机械操作**（转 PDF、导出、截图、修 bug、纯文字改动）。
- **三方向初稿形态（必须是看得见的真实视觉，不是文字描述）**：网页/信息图/原型 → 每方向 1 个完整 HTML + 截图；多页 deck → 每方向 2 页代表页；动画/宣传片 → 每方向 1 张**方向板**（hero 关键帧真实静帧截图 ×1-2 + 色板条 + 一句气质定位 + 参照作品名），❌ 不是三支成片，✅ 但必须是渲出来的画面；封面/单图 → 每方向 1 张真实出图。
- **展示后必须停**：三方向摆出来后**结束回合等用户选择**，不得自行选定继续 —— **包括 autonomous / 无人值守会话**（这是真正只有用户能做的决策，停轮不算阻塞）。
- **选择无效铁律**：绝不让用户在"只有文字、没看到视觉"时选风格。三版布局骨架必须互异（不许共用骨架只换色换字体）。

**A3 · Gate 文件协议（检查点的物化，任何授权语气不豁免）**
三个关键检查点物化为**项目目录里必须存在的文件** —— 文件不在 = 环节没做：

| Gate 文件 | 对应环节 | 什么时候必须有 |
|---|---|---|
| `brand-spec.md` | 品牌资产协议产物 | 涉及具体品牌/产品的任何设计 |
| `direction-approved.md` | 三方向真实展示 + **用户选择原话**记录（含三版初稿截图路径） | 实现开工前；≥45s 长片渲染前有 hook 硬检查 |
| `导演稿.md` / director's notes | 长片/launch film 的分镜与视觉密度条款（**最低要求 = 轻量分镜卡格式**） | ≥20s 动画开工前；<20s 不强制导演稿但分镜卡照画 |

**「用户说继续」授权的是进入下一步，不是跳过该步内部的 gate。** 跳过必须用户明说，且把「用户明示跳过」写进对应 gate 文件。**弱 runtime 降级模式不豁免 gate 文件。**

**A4 · 标准流程（10 步，5 个 🛑 检查点）**
1. **理解需求** —— 先做 A1 事实验证；新/模糊任务问 clarifying questions（**问题清单一次性发出，等用户批量答完再走**）；PPT 走固定交付链（HTML deck → 自动出 PDF → 询问才出可编辑 PPTX；**≥5 页必须先做 2 页 showcase 定 grammar**）；🔴 **三方向硬门**。
2. **探索资源 + 抽核心资产**（不只是抽色值）—— 涉及具体品牌时走品牌资产协议五步（问 → 搜官方渠道 → 下载 → 验证+提取 → 固化 `brand-spec.md`）；🛑 **检查点2·资产自检**：实体产品要有产品图（不是 CSS 剪影）、数字产品要有 logo+UI 截图、色值从真实 HTML/SVG 抽。**缺了就停下补，不硬做。**
3. **先答 form 推导五问，再规划系统** —— 叙事角色 / 观众距离（10cm 手机→10m 投屏）/ 视觉温度 / 容量估算 / **视觉母题**（这个内容独有的视觉元素，答不出说明在靠风格标签抽签）。🛑 **检查点3：五问答案 + 系统口头说出来等用户点头再写代码。**
4. 构建文件夹结构（`项目名/`；不要 bulk copy >20 个文件）。
5. **对齐 pass** —— HTML 里写 assumptions + placeholders + reasoning。🛑 **检查点4：尽早 show 给用户（哪怕只是灰块+标签）。**
6. **Full pass** —— 填 placeholder、做 variations、加 Tweaks；做到一半再 show 一次。
7. **验证** —— Playwright 截图 + 查控制台错误。🛑 **检查点5：交付前自己肉眼过一遍浏览器**（AI 写的代码常有 interaction bug）。
8. 总结：极简，只说 caveats 与 next steps。
9. **动画默认带 SFX + BGM** —— 无声版本等于半成品；**BGM + SFX 双轨制必须同时做**；交付前 `ffprobe` 确认有 audio stream。
10.（可选）**专家评审** —— 5 维度各 0-10 分：哲学一致性 / 视觉层级 / 细节执行 / 功能性 / 创新性；输出总评 + Keep + Fix（⚠️致命/⚡重要/💡优化）+ Quick Wins。

**检查点原则**：碰到 🛑 就停下，明确说"我做了 X，下一步打算 Y，你确认吗？"然后**真的等**。

**A5 · 技术红线（动手前必读 `references/react-setup.md`）**
React+Babel 用 pinned 版本；① **never** 写 `const styles = {...}`（多组件命名冲突会炸），必须 `const terminalStyles = {...}`；② 多个 `<script type="text/babel">` 之间**scope 不共享**，必须 `Object.assign(window, {...})` 导出；③ **never** 用 `scrollIntoView`；④ 手写 Stage/Sprite 必须 (a) 第一帧同步设 `window.__ready = true` (b) 检测 `window.__recording === true` 时强制 `loop=false`。**固定尺寸内容**（幻灯片/视频）必须自己实现 JS 缩放（auto-scale + letterboxing）。**幻灯片架构**：🔴 默认且强烈推荐**多文件 + 概览墙**（每页独立 HTML + `assets/deck_index.html`，**直接用别重写**）；单文件仅限 ≤5 页极简 pitch。

**A6 · 反 AI slop（核心）**
**AI slop = 训练语料里最常见的"视觉最大公约数"** —— 紫渐变、emoji 图标、圆角卡片+左 border accent、SVG 画人脸。它们不是丑，而是**不携带任何品牌信息**。逻辑链：用户要的是**他的品牌被认出来** → AI 默认产出 = 所有品牌的平均 = **没有任何品牌被认出来** → 所以反 slop 不是审美洁癖，是**替用户保护品牌识别度**。
- **禁**：激进紫色渐变 / emoji 作图标 / 圆角卡片+左彩色 border accent / SVG 画 imagery（人脸/场景/物品）/ **CSS 剪影或 SVG 手画代替真实产品图** / Inter-Roboto-Arial 作 display / **GitHub-dark 偷懒解（均匀深蓝底 `#0D1117` + 通用青紫霓虹 glow）**。
- **唯一合法破例**：**品牌本身就用** —— 品牌 spec 明写了，那它就不是 slop，是品牌签名。
- ⚠️ **别把整片暗色大胆派一起误杀**：只禁「均匀深蓝底+通用霓虹 glow」这一种偷懒解；电影级戏剧光影、暖色赛博、暗场叙事都是**有作者意图的暗色**，携带强风格信息。
- **正向做**：`text-wrap: pretty` + CSS Grid + 高级 CSS；用 `oklch()` 或 spec 里已有的色，**不凭空发明新颜色**；配图优先 AI 生成，HTML 截图仅精确数据表用；文案用「」不用 ""；**一个细节做到 120%，其他做到 80%**。
- **系统优先不要填充**：**Don't add filler content**，每个元素都必须 earn its place，空白用构图解决。警惕 data slop（没用的数字/图标/stats）、iconography slop（每个标题都配 icon）、gradient slop（所有背景都渐变）。**One thousand no's for every yes**。
- **Placeholder > 烂实现**：没图标就留灰块+文字标签，别画烂 SVG；没数据就写 `<!-- 等用户提供真实数据 -->`，别编造假数据。

**A7 · 产出要求**
HTML 命名描述性（`Landing Page.html`、`iOS Onboarding v2.html`）；大改版 copy 一份旧版；避免 >1000 行大文件（拆多 JSX）；幻灯片/动画的播放位置存 localStorage；HTML 放项目目录（不要散落到 `~/Downloads`）；最终产出用浏览器打开检查或 Playwright 截图。**水印仅在动画产出**（幻灯片/信息图/原型/网页一律不加）。

---

## 骨架 B · `apple-design` 的**设计口径**（token / 圆角 / 栅格 / 触达 / 字体 / 颜色 / 组件）

> 全文 821 行（三部分：§0 原则 / Part A 手感 / Part B 规格 / Part C HIG 原文）：`../../design-parts/apple-design/SKILL.md`。数值细节与完整 CSS 下钻 `resources\design-tokens.css`、`resources\ui-patterns.md`、`resources\components.jsx`、`REFERENCE.md`。**HIG 原文查证**必须先 grep `references\topic-index.md` 定位再读全文（别通读 172 篇）。**权限边界：对设计意图权威，对 API 名从不权威**（别从 HIG 散文里编 SwiftUI/UIKit 的 API）。

**B1 · 间距：8pt 栅格** —— `4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 48 px`。
**B2 · 触达目标** —— **iOS 最小 44×44pt**；**visionOS 最小 60pt**；小视觉元素周围补足 padding 把命中区撑到规格。
**B3 · 圆角（同心设计）** —— 刻度 `8 / 12 / 16 / 20 / 24 / 9999px`；**同心规则：内半径 + padding = 外半径**（例：8px 内 + 8px padding = 16px 外）。**形状一致性锁**：整页只用一个圆角体系，混用必须有成文规则并处处遵守。
**B4 · 字体** —— 栈：`-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif`；等宽用 `'SF Mono', SFMono-Regular, Menlo, Monaco, monospace`。
字号阶梯（iOS）：`11 Caption2 / 12 Caption1 / 13 Footnote / 15 Subhead / 17 Body（默认）/ 17 Headline semibold / 20 Title3 / 22 Title2 / 28 Title1 / 34 LargeTitle`。
**≥20pt 用 SF Pro Display，<20pt 用 SF Pro Text**；字距随字号变（大字号负字距、正文近 0，**绝不用一个值打天下**）；行高与字号反向（大标题紧、正文松）；层级 = 字重+字号+行高**一组**；尊重用户文字大小（间距用 `rem`/`em` 不写死 px）；默认用系统字体。
**B5 · 颜色** —— 系统色（blue `#007AFF` / green `#34C759` / indigo `#5856D6` / orange `#FF9500` / pink `#FF2D55` / purple `#AF52DE` / red `#FF3B30` / teal `#5AC8FA` / yellow `#FFCC00`）、灰阶 `gray1-6`、语义色 `label-primary/secondary/tertiary/quaternary`、背景 `bg-primary/secondary/tertiary`、分隔线 `separator`/`separator-opaque`，**浅色与深色各一套**（深色见 `resources\design-tokens.css`）。对比度：正文 ≥4.5:1、大字号 ≥3:1。
**B6 · 组件口径要点** —— 按钮：主按钮**胶囊形** `border-radius:9999px` + `min-height:44px` + system-blue 底白字 600 字重；次按钮同形 + `rgba(0,122,255,0.1)` 底；按压 `scale(0.98)`。卡片：实底 + `16px` + 克制阴影；分组样式外层 `bg-secondary` 内层 `bg-tertiary` 用 `separator` 分隔。输入框：`min-height:44px` + `bg-secondary` + `12px`，聚焦 `0 0 0 4px rgba(0,122,255,0.3)`。标签栏：固定底部 `49px` + 安全区 padding，每 tab ≥44×44pt，**永远带文字标签**（绝不只放图标），选中用**填充式** SF Symbols / 未选中用线框式，支持红色椭圆角标。工具栏：三段（前/中/后），最多 3 组，主操作在尾部，返回按钮圆形只有符号。Sheet：detents `large`(100%) / `medium`(50%)，抓手 36×5px，完成在右上、取消在左上，背板 `rgba(0,0,0,0.4)`。Alert：仅关键信息、最多 3 键、**用具体动词标题避免"好"**、宽度 270px、`14px` 圆角。列表：最小行高 44px，信息按钮展详情、`>` 导航子视图，分组样式 10px 圆角 + 内嵌分隔线从 60px 起。
**B7 · 材质口径（重要裁决）** —— **默认实底**。材质是**层级工具不是装饰**，只在两个正当场景用：① 悬浮 chrome 覆盖滚动内容；② dim-to-focus 模态。**必须提供非玻璃回退**。用 `backdrop-filter: blur(20px) saturate(180%)`；**绝不要把一层浅色半透明叠在另一层上**（可读性会塌）；亮的上边缘（`border-top: 1px solid rgba(255,255,255,.4)`）= 光打在材质上；滚动边缘用渐变遮罩而不是 1px 硬分隔线；**要"材质化"不要只淡入**（模糊半径与缩放一起动）。SF Symbols 用线框（工具栏）/ 填充（标签栏）变体，永远带 `aria-label`。
**B8 · 动效口径（与 Part A 的分工）** —— **手势驱动、可被打断的东西一律用弹簧**（下钻 Part A：damping 1.0 默认 / 动量才加 ~0.8；速度交接；动量投射 `(v/1000)·d/(1−d)`，`d≈0.998`；从当前值起步；橡皮筋）。**非手势的状态过渡**（hover/focus/颜色/淡入淡出/主题切换）用曲线 token：`--ease-default cubic-bezier(.25,.1,.25,1)`、`--ease-out cubic-bezier(0,0,.58,1)`、`--ease-in-out cubic-bezier(.42,0,.58,1)`、`--ease-spring cubic-bezier(.175,.885,.32,1.275)`；时长 `100ms 微交互 / 200ms hover-focus / 300ms 标准 / 500ms 复杂`。**减弱动态**：换交叉淡入 + 去掉过冲，**不要全局灭掉时长**（那会把反馈一起杀掉）；响应 `prefers-reduced-motion` / `prefers-reduced-transparency` / `prefers-contrast`。
**B9 · 输出格式** —— 完整可运行代码 + 明暗模式（CSS 自定义属性）+ 设计理由（HIG 合规点）+ 响应式断点 + 无障碍属性（`aria-*`/`role`）。**验收前过 Best Practices 检查表**（排版阈值 / 双主题颜色 / 8pt 栅格 / 44pt / 同心圆角 / 标准缓动 / WCAG AA / 平台惯例 / 默认实底 / 没编 API 名）。

---

## 骨架 C · `frontend-design` 的**审美关键部分**

> 全文 1299 行：`../../design-parts/frontend-design/SKILL.md`。**§14 的 Pre-Flight 检查表（50+ 项）交付前必须逐条跑** —— 骨架里只列最常翻车的那些。**范围只覆盖营销面**（落地页 / 作品集 / 改造）；仪表盘、数据表、多步表单不在范围内（走官方设计系统）。

**C1 · 先出 Design Read（一行）** —— 动代码前声明：**"Reading this as: \<页面类型> for \<受众>, with a \<气质> language, leaning toward \<设计系统或审美家族>."** 推断信号：页面类型 / 用户的 vibe 词 / 参考链接 / **受众**（受众决定审美，不是你的品味）/ 已有品牌资产 / **静默约束**（无障碍优先、公共部门、受监管行业、儿童产品 —— **这些约束覆盖审美偏好**）。brief 真歧义时**只问一个问题**；能自信推断就别问。
**C2 · 三旋钮（先设再动手）** —— `DESIGN_VARIANCE`（1 完全对称 → 10 艺术化混乱）、`MOTION_INTENSITY`（1 静态 → 10 电影级）、`VISUAL_DENSITY`（1 美术馆 → 10 驾驶舱）。**基线 8 / 6 / 4**，按 Design Read 覆盖。minimalist/clean → 5-6/3-4/2-3；premium consumer/Apple-y → 7-8/5-7/3-4；playful/Awwwards → 9-10/8-10/3-4；trust-first/公共部门 → 3-4/2-3/4-5；改造-保守 → 对齐现有；改造-重做 → +2/+2。
**C3 · 反默认清单（LLM 默认）** —— 禁：AI 紫渐变 / 深色 mesh 上的居中 hero / **三张等宽 feature 卡** / 到处 glassmorphism / 无限循环微动效 / Inter + slate-900。`DESIGN_VARIANCE > 4` 时**禁居中 hero**（改用 50/50 分屏、左文右图、非对称留白、滚动钉住），例外：editorial/manifesto/launch。
**C4 · 排版纪律** —— **衬线非常不鼓励作为默认**（"creative brief = serif" 是生产测试里最常被抓的 AI tell）；只有品牌 brief 点名衬线、或审美家族确实是 editorial/luxury/publication 且你能说清为何这个衬线配这个品牌时才用。**明确禁用 `Fraunces` 与 `Instrument_Serif`**。无衬线 display 是默认（Geist / Outfit / Cabinet Grotesk / Satoshi / GT Walsheim / PP Neue Montreal…）。**强调用同字族的斜体或加粗**，不许往 sans 标题里塞一个 serif 词。**只强调标题里一个词 = 破绽**。**斜体降部 clearance**：斜体词含 `y g j p q` 时 `leading-[1]`/`none` 会切掉降部，用 `leading-[1.1]` + `pb-1`。**行长默认 <80 字符**。用 1-2 个字族，两个则必须明显不同。
**C5 · 配色纪律** —— **最多 1 个 accent**，饱和度默认 <80%。**LILA 规则**：AI 紫/蓝 glow 默认禁止（中性底 Zinc/Slate/Stone + 高对比单 accent）。**颜色一致性锁**：选定 accent 后**整页一致**（暖灰站不许第 7 节突然来个蓝 CTA）。**高级消费配色禁令**（第二大 AI tell）：禁"暖米色/奶油 + 黄铜/陶土/赭石 + 浓缩咖啡深字"这套默认（具体 hex 清单见全文 §4.2），改用 Cold Luxury / Forest / Black and Tan / Cobalt+Cream / Terracotta+Slate / Olive+Brick+Paper / 纯单色+一个饱和 pop，**且不许连续两个项目用同一家族**。深色模式：**禁纯 `#000000` 与纯 `#ffffff`**（用 off-black / off-white），对比度正文 AA、hero 到 AAA，层级对等，品牌色不失真。
**C6 · 布局与主题硬规则** —— **Hero 必须装进首屏**：标题桌面 ≤2 行、副文案 ≤20 词且 ≤4 行、CTA 不滚动可见；**hero 顶部 padding 上限 `pt-24`**；**hero 最多 4 个文本元素**（eyebrow **或** 品牌条 / 标题 / 副文案 / CTA），**禁** CTA 下方小 tagline、hero 内信任微条、定价提示、功能 bullet；**"Used by" logo 墙放在 hero 下面不在里面**。导航桌面**必须一行**、高度 ≤80px。**eyebrow 上限：每 3 节最多 1 个**（机械计数 `uppercase tracking`）。**禁 split-header**（左大标题+右小说明段）。**Zigzag 上限：连续 ≤2 段**图文左右交替。**板块布局家族不得重复**（8 节至少 4 种家族）。bento 单元数 = 内容条数，**不许留空单元**。**主题锁**：整页一个主题，不许中途反色。**形状一致性锁**同上。**长列表（>5 项）换组件**（2 栏分组 / 卡片网格 / tabs / 滚动 pills / 轮播），不要 `<ul>` + 每行 hairline。
**C7 · 文案纪律** —— 交付前 **COPY SELF-AUDIT**：逐条重读页面上每个可见字符串，改掉语法破碎、指代不明、像 AI 幻觉、装深沉的句子。**数字不许假精确**（`92%`/`4.1×` 要么来自真实数据，要么明确标 mock，AI 编的规格美感禁止）。禁通用名（John Doe → 真实感的本土名）、禁 Acme/Nexus 这类 startup slop 名、禁 "Elevate/Seamless/Unleash/Next-Gen" 空动词。一个人一个意图，**一个 CTA 一个意图**（"Get in touch"+"Let's talk" 同时出现 = Fail）。按钮文字桌面**不得折行**。**Em-dash（`—`）与 en-dash（`–`）作分隔符完全禁用**（用普通连字符 `-`）—— 这是第一大 tell。
**C8 · 视觉资产纪律** —— 落地页/作品集是**视觉产品**，纯文字页不是极简是不完整。优先级：① **有生图工具就必须用**（hero 摄影/产品图/纹理）；② 真图（`picsum.photos/seed/{描述性种子}/{w}/{h}`，或品牌素材）；③ 都没有 → **留明确标注的占位槽**并在结尾告诉用户需要哪些图。**哪怕极简站也至少 2-3 张真图**。**禁 div 拼的假截图**（假 dashboard / 假终端 / 假任务列表 = #1 LLM tell）。logo 墙用真 SVG（Simple Icons / devicon），自造品牌要自造 monogram，**logo 墙只放 logo**（不许在下面标注行业词）。
**C9 · 动效纪律** —— **每个动画必须能用一句话说出它沟通了什么**（层级 / 叙事 / 反馈 / 状态变化）；说不出来就删。**"声明了动效就要真有动效"**：`MOTION_INTENSITY > 4` 的页面必须真的会动。**marquee 每页最多 1 个**。**禁 `window.addEventListener('scroll')`**（用 Motion `useScroll()` / ScrollTrigger / IntersectionObserver / CSS scroll-driven）。只动 `transform` 与 `opacity`。连续值**禁用 `useState`**（用 `useMotionValue`/`useTransform`）；磁吸/指针物理必须走 Motion 的 motion value。`MOTION_INTENSITY > 3` 的动效**必须**响应 `prefers-reduced-motion` 并降级为静态。**一个编排好的时刻胜过节节 fade-and-slide-up、卡卡 hover 过渡**（后者是通用默认，读起来就是 AI 生成）。
**C10 · 交付前 Pre-Flight** —— 全文 §14 有 50+ 条，逐条跑，**一条打不了勾就不算完成**。最常翻车的：零 em-dash / 主题锁 / 颜色一致性锁 / 形状一致性锁 / 按钮对比度 / 表单对比度 / hero 装进首屏 / eyebrow 计数 ≤⌈节数/3⌉ / 无重复 CTA 意图 / 真图且无假截图 / 无 `window.addEventListener('scroll')` / 减弱动效已包 / 暗色模式两套都测过 / 移动端折叠显式声明 / 用 `min-h-[100dvh]` 不用 `h-screen`。

---

# 二、按需分诊（命中才加载）

| 用户要的产物 | 成员 | 完整指令读这里 |
|---|---|---|
| **浏览器验收 / 设计系统探索**：要真在浏览器里核一遍产出，或做设计系统探索、对既有仓库做视觉重构 | `web-design-engineer` | `../../design-parts/web-design-engineer/SKILL.md` |
| **UI 打磨与 UI 代码审查**：组件细节、隐形手感、按压反馈、过渡质量 | `emil-design-eng` | `../../design-parts/emil-design-eng/SKILL.md` |
| **手机原生手感**：Web 应用做成手机原生（粘滞 hover、点击高亮、100vh、输入缩放、刘海安全区、下拉刷新、PWA、底部弹层） | `mobile-native` | `../../design-parts/mobile-native/SKILL.md` |

**叠加规矩**：
1. `web-design-engineer` 只在两种情况下叠加：① 需要**浏览器验收 QA**；② 要**设计系统探索**或对既有仓库做**视觉重构**。它**不夺 huashu 的主导权**。
2. `emil-design-eng` 是**审查标准与输出格式**：强制 `| Before | After | Why |` 三列 markdown 表格（不许 "Before:"/"After:" 分行列表）；另含"该不该动"的频率门槛。是**审查**工具，不是动效实现工具。
3. `mobile-native` 只在目标是手机端时叠加，且必须**在真机上验**。
4. **分诊不取消骨架** —— 骨架 A/B/C 照常生效，这三个是"额外多读一份"。

## 冲突时的优先级

**骨架 A（huashu 流程硬门）> 骨架 C（frontend 审美禁令）> 骨架 B（apple 工艺规格）**。三者不冲突时全守；真冲突（例如 huashu 的 Gate 协议与 frontend 的 Pre-Flight 对同一件事要求不同）时**以 huashu 流程为准，并把分歧拿出来问用户**。

---

# 三、边界

- **与 `/motion`、`/impeccable` 的边界**：见 [`../../BOUNDARIES.md`](../../BOUNDARIES.md) 的「三、设计与其他领域」。
- **不做的事**：生产级 Web App、需要后端的系统（huashu 明确不适用）；**仪表盘 / 密集数据 UI** 走 `frontend-design` §2 列出的**官方设计系统**（Fluent / Material / Carbon / Atlassian / Polaris / Primer / GOV.UK / USWDS / Radix / shadcn），别拿营销页规范去糊仪表盘。

# 四、兜底

产物形态定不了产线时 —— **问用户一句**（「你要的是一条能发的成片，还是一个能在浏览器里点的页面？」），**不要硬猜、不要多条线都加载**。

# 五、加载与路径契约（骨架 → 全文的下钻表）

| 什么时候下钻 | 读什么 |
|---|---|
| 真要动手产出（HTML/PPT/动画） | `huashu-design\SKILL.md` 全文 + 按其 `References路由表` 读对应 `references\`（**只读当前任务那 1-2 个，不要全读**） |
| 要具体数值/CSS/组件样板 | `apple-design\SKILL.md` 的 Part B + `apple-design\resources\design-tokens.css`、`ui-patterns.md`、`components.jsx`、`REFERENCE.md` |
| 要问 Apple 官方怎么说 | 先 grep `apple-design\references\topic-index.md` 定位，**再读那篇文章全文**（别通读 172 篇） |
| 要交付前过检查表 | `frontend-design\SKILL.md` §14 Pre-Flight（50+ 项逐条）+ §4/§9 的完整禁令清单 |
| 命中分诊三件 | 读该成员 `SKILL.md` 全文 + 它自己的伴生文件 |

**相对路径一律解析到该成员自己的目录**（`../../design-parts/<成员>/`），不是当前工作目录。跑脚本用绝对路径或先 `cd` 到成员目录。

# 六、撤销与回滚

- **成员位置**：全在 `../../design-parts/`，**不要移回** `~\.agents\skills/`（否则 `/` 菜单重新出现一堆重叠入口）。
- **回退某次合并**：⚠ 2026-10-28 清理 skill 副本时把 `~\.agents\_archived\` 一并删掉了（清理前没核到这条引用），2026-10-12 合并前的原文不在本机了。两个有来源记录、可精确还原：`frontend-design` ← `https://github.com/anthropics/skills.git`（`skillPath` 见 `.agents\.skill-lock.json`）、`design-taste-frontend` ← `https://github.com/leonxlnx/taste-skill.git`；clone 后取对应目录、把正文写回 `design-parts\<成员>\SKILL.md` 并改 `name` 即可。`apple-design\`、`apple-design-skill\`、`apple-hig-designer\` 无来源记录，其中 HIG 等内容已在 `design-parts\apple-design\`（含 `resources\`、`references\`、README 的授权说明）里保留。
- **本文件的三节骨架若与成员全文漂移**，**以成员全文为准**，并把骨架同步过来。
