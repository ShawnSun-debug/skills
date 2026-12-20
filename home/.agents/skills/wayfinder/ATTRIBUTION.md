# 来源与取舍（wayfinder 融合）

入口 `SKILL.md` 是重写的，不是任何一份的删改版。原文逐字放在 `references/sources/`，只作溯源用，加载优先级最低。冲突时以 `SKILL.md` 为准。

原 wayfinder 已引用的四个外层技能（`grill`、`research`、`prototype`、`domain-modeling`）里，前三个本机存在；`domain-modeling` 不存在，因此所有指向 `../../code-parts/domain-modeling/SKILL.md` 的强制阅读指令已删除，改为调用 `grill`（它本身就负责术语表与决策记录）。

## 采用

| 来源 | 安装量 | 拿走了什么 | 落在哪 |
|---|---|---|---|
| `phuryn/pm-skills` → `pre-mortem` | 11K | 事前验尸那一问（“如果到目的地才发现错了，坏在哪”）、威胁分档（Tigers / Paper Tigers / Elephants）、不确定时按最坏处理 | **Risk test on the fog** |
| `riekelt/technical-writer` → `recording-decisions` | 30.4K | 决策五要素（决策 / 背景 / 反对理由 / 已接受的代价 / 何时重开）、append-only、用 supersede 而不是改写、否定结果也是结果 | **Recording a decision** |
| `anthropics/knowledge-work-plugins` → `synthesize-research` | 4.6K | 三角验证、观察与推断分离、保留矛盾、按频率×影响定优先 | **Evidence bar for research tickets** |

## 不采用

| 来源 | 为什么不采用 |
|---|---|
| `github/awesome-copilot` → `create-architectural-decision-record`（10.3K） | 目录已拉不到（仓库文件树超限）；且从其组织方式看是编码式条目（POS-001 这种），官僚成本高、决策质量收益低。`recording-decisions` 更短更硬，只用它 |
| `bmad-code-org/bmad-method` → `bmad-retrospective`（19.7K） | 本轮不做：复盘针对“走完的地图”，而 wayfinder 的一次会话上限就是一张票，复盘时机在整张地图收尾时，当前用不上。需要时再加 |
| 各类依赖图 / 关键路径技能 | 安装量只有 33–94，且 wayfinder 用跟踪器**原生** issue 依赖表达前沿，再叠一层是重复建设 |

## 改名说明

`research-synthesis` 在生态里的显示名与实际内容不符：它是**用户调研合成**（访谈 / 问卷 / 工单），不是技术调研。本轮只取其中可迁移的通用手段（三角验证、观察与推断分离、保留矛盾、优先级矩阵），不搬它的问卷与人物画像流程。

## 故意没搬的部分

- `pre-mortem` 的落地清单与 `PreMortem-*.md` 存档：wayfinder 用票和地图承载，不需要再建一份文件
- `synthesize-research` 的 `/synthesize-research $ARGUMENTS` 入口与连接器占位符：它们是那套插件的运行时约定，在 wayfinder 里没有对应物
- `recording-decisions` 的 ADR 目录结构建议：wayfinder 的决策载体是 issue 评论与地图索引，不是 `docs/adr/`

## 许可

原文版权归各自作者，许可随上游仓库（`phuryn/pm-skills`、`riekelt/technical-writer`、`anthropics/knowledge-work-plugins`）；本地仅作溯源副本，未改动内容。
