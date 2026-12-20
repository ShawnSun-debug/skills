---
name: ask-matt
description: "Unified personal skill hub and router over all locally installed skills (Matt Pocock engineering flows, /grill, /code-architecture, /writing, /design, /motion, and standalone tools). Use whenever the user invokes /ask-matt, mentions ask-matt, asks which skill or workflow to use, or wants to dispatch a task straight into the right skill without remembering individual skill names. Use for: ask-matt, 用哪个技能, 推荐技能, 技能路由, 技能导航, 走什么流程, 帮我选skill, which skill, what workflow."
---

# /ask-matt — 全站技能总控入口（指路 + 直达）

你不需要记住本机几十个技能名，**直接叫 `/ask-matt` 即可**。本入口负责**识别意图 → 锁定技能 → 直接读全文开工**（或只给路线建议）。

## 运行模式（先判模式，再行动）

1. **带具体任务来**（如「用 ask-matt 帮我审一下当前分支」「用 ask-matt 把这个想法问透并拆票」）→ **直达执行**：
   - 先用一句话说明命中的技能（及后续流程，若有多步），**立刻按下方路径读取目标 `SKILL.md` 全文**并严格按其规矩开始执行，不要让用户再敲第二个命令。
   - 若命中域路由（`/grill`、`/code-architecture`、`/writing`、`/design`、`/motion`），按需一并读路由与目标成员全文。
2. **只问选型 / 问流程**（如「我现在该用哪个技能？」「大项目怎么开局？」）→ **只指路不动手**：
   - 给出推荐路径与一句话理由；在说明某技能具体行为或建议跳过某步前，**先读该技能 `SKILL.md`**，绝不凭本页摘要臆测。
3. **意图跨界或有歧义**（如只说「帮我审一下」「帮我优化一下」）→ **先问一句再分发**：
   - 严格按 [`../../BOUNDARIES.md`](../../BOUNDARIES.md) 裁决边界（例如「审代码 / 审 UI 手感 / 审动效？」），**绝不瞎猜，也绝不多线同时加载**。

---

## 一、快速意图分诊表（按「我现在想干嘛」）

| 你现在想做什么 | 命中入口 / 成员 | 直接读取路径 |
|---|---|---|
| **把一个想法聊透**（有项目仓库，顺便记 `GLOSSARY.md` + ADR） | `/grill` → `grill-with-docs` | `../../grill-parts/grilling/SKILL.md` + `../../code-parts/domain-modeling/SKILL.md` |
| **纯口头把想法问透**（无仓库、不落盘） | `/grill` → `grill-me` | `../../grill-parts/grilling/SKILL.md` |
| **重讲刚才没听懂的话 / 澄清上一句** | `/wait-what` | `../../../.dsh/skills/wait-what/SKILL.md` |
| **首次在当前仓库启用工程流**（配 tracker、标签、文档目录） | `/setup-matt-pocock-skills` | `../../../.dsh/skills/setup-matt-pocock-skills/SKILL.md` |
| **把已聊清的方案写成 Spec → 拆成带依赖的 Tickets** | `/to-spec` → `/to-tickets` | `../../../.dsh/skills/to-spec/SKILL.md`、`../../../.dsh/skills/to-tickets/SKILL.md` |
| **按 Spec 与票实现代码**（`implement` 已删，只有 `implement-spec`） | `/implement-spec` | `../../../.dsh/skills/implement-spec/SKILL.md` |
| **测试先行写功能/修 bug（红-绿-重构）** | `/code-architecture` → `tdd` | `../../code-parts/tdd/SKILL.md` |
| **审代码变更（Standards + Spec 双轴并行）** | `/code-architecture` → `code-review` | `../../code-parts/code-review/SKILL.md` |
| **排查难缠 bug / 性能退化 / 合并冲突** | `/code-architecture` | `../code-architecture/SKILL.md` |
| **整理模块架构 / 深模块设计 / 领域模型 / 门禁** | `/code-architecture` | `../code-architecture/SKILL.md` |
| **写 PR 正文 / 做会话复盘** | `/pr` / `/retro` | `../../../.dsh/skills/pr/SKILL.md`、`../../../.dsh/skills/retro/SKILL.md` |
| **整理外部 Issue / PR（分拣成 agent-ready brief）** | `/wayfinder` | `../wayfinder/SKILL.md` |
| **超大型迷雾项目（一次会话装不下，先画决策地图）** | `/wayfinder` | `../wayfinder/SKILL.md` |
| **写可运行抛弃式原型 / 查一手资料 / 会话交接** | `/prototype`、`/research`、`/handoff` | `../../../.dsh/skills/<技能名>/SKILL.md` |
| **写给人类看的文章**（挖碎片 → 旅程 beats 或逐段成文 shape） | `/writing` | `../writing/SKILL.md` |
| **写给 Agent 看的文档**（Skill、`AGENTS.md`、规范文档） | `/writing-for-agents` | `../../../.dsh/skills/writing-for-agents/SKILL.md` |
| **写/重构库的完整文档站** | `/perfect-docs` | `../perfect-docs/SKILL.md` |
| **做网页 / 原型 / PPT / 信息图 / Apple 风 UI / UI 手感审查** | `/design` | `../design/SKILL.md` |
| **写 Web/Expo 动效、审动效、或导出 10–60s 宣传片 MP4/GIF** | `/motion` | `../motion/SKILL.md` |
| **现代 HTML/CSS/JS 最佳实践 / Astryx 组件库 / 逆向工程** | `modern-web-guidance` / `astryx` / `reverse-engineer-anything` | `../<技能名>/SKILL.md` |

> **2026-12-14 第二轮重构后**：`triage`、`claude-handoff` 已删除；`poteto-help` 改名 `ask-poteto`，`swarm` 改名 `ds-swarm`（与 DSH 的 lead-team 合并），`unslop`+`renhua` 合并为 `unslopyy`，`ketchup-video` 并入 `ketchup`，`show-me-your-work` 并入 `bro`，`make-pr-easy-to-review` 并入 `pr`，三种 thermo 并入 `code-review`，24 条 `principle-*` 并入 `principles`。
>
> **2026-12-14 起 `.dsh/skills` 是主库**：`implement`、`wizard`、`chief-of-staff`、`software-factory`、`scaffold-exercises` 已删除；`tdd`、`teach`、`grill` 等同名项已只在 `.dsh` 保留，本目录不再有同名副本。Matt Pocock 版 TDD 走 `../../code-parts/tdd/SKILL.md`。

---

## 二、标准工程主流程（Idea → Ship）

```text
首次进仓库: /setup-matt-pocock-skills
    │
    ▼
1. 问透想法: /grill (grill-with-docs → 沉淀 GLOSSARY.md + ADR)
    ├── 纸上谈不定 → /handoff → /prototype → /handoff 回来
    ▼
2. 拆分计划 (多会话大需求): /to-spec → /to-tickets
    ▼
3. 编码与验证:
    ├── 单票推进: /implement (每票之间 /clear)
    ├── 整单并行: /implement-spec (按任务图并发落地到集成分支)
    └── 底层默认串联: ../../code-parts/tdd + ../../code-parts/code-review
    ▼
4. 交付与进化: /pr (写 PR 正文) → /retro (改进环境/规范/自动化检查)
```

### 三条常见切入点（On-ramps）
- **外部 Issue / PR 堆积** → `/wayfinder` 画决策地图；`/to-tickets` 产出的票已是 agent-ready，直接 `/implement-spec`。
- **线上/本地出疑难故障** → `../../code-parts/diagnosing-bugs/SKILL.md`（先建红灯紧反馈环再修）→ `/retro`（若缺好接缝再跑 `improve-codebase-architecture`）。
- **超大型、方向未明的绿地/重构** → `/wayfinder`（建决策地图，只产决策不写代码）→ 地图明朗后汇入 `/to-spec` → `/to-tickets` → `/implement`。

---

## 三、上下文卫生与阶段切换（Phase Boundaries）

- **Smart Zone（~150k tokens）**：步骤 1→2（`grill` → `to-spec` → `to-tickets`）尽量留在同一个连续上下文里；进入每个 `/implement` 时再清上下文轻装上阵；`/retro` 在清上下文之前跑（或指向会话日志）。
- **阶段边界五选一**（详细决策树见 [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md)）：
  - **Continue**：留在当前会话（最先排除：上下文没脏、没超限就继续）。
  - **`/clear`**：当前上下文对下一步毫无价值，直接清空。
  - **`/handoff`**：需要跨目录、换工具/同事、或在阶段中途分叉支线任务时，写可移植交接文档。
  - **Subagent**：把边界清晰的局部任务丢给独立窗口拿回报告。
  - **`/compact`**：压缩当前上下文并开启新会话（兜底默认）。

---

## 四、铁律与单一真值

1. **绝不凭摘要执行**：命中任意技能后，**必须先读目标 `SKILL.md` 全文**（以及它引用的伴生文件）再动手。
2. **禁止用 Skill 工具硬调 `*-parts/` 里的旧名字**：所有移入 `*-parts/` 的成员一律按相对路径直接读取。
3. **冲突裁决与全站目录总表**：以 [`../../BOUNDARIES.md`](../../BOUNDARIES.md) 为唯一真值。
