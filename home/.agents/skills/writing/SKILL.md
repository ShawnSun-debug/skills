---
name: writing
description: "Turn raw material into finished writing: dig fragments out of notes and sources when there is no structure yet; shape material you already have into a beat-by-beat journey where each step unlocks the next; or grow it into a piece that advances paragraph by paragraph, choosing the form of each block as you go. Not for: documents aimed at agents — skills, AGENTS.md, referenced docs — which use /writing-for-agents; research and source verification, which use /research. Use for: 写作, 写文章, 写长文, 写稿, 素材, 碎片, 笔记, 大纲, 结构, 成文, 段落, 节奏, 打磨文字, writing, article, draft, fragments, beats, outline, essay."
disable-model-invocation: true
---

# /writing — 写作统一入口

**三个成员，一个入口。** 收到任务**先分诊**，**再**读对应成员的 `SKILL.md` 全文，按其标尺与输出格式执行。

> - **独立同族入口**：面向 agent 的文档去 `/writing-for-agents`；一手资料调研去 `/research`（其产出可直接作为本入口素材）。
> - 成员全部存放在 `../../writing-parts/`（全站路由规则见 [`../../BOUNDARIES.md`](../../BOUNDARIES.md)），**不要移回 `skills/`**。

## 分诊表（按「探索还是推进」）

| 用户要的产物 | 成员 | 完整指令读这里 |
|---|---|---|
| **explore（探索）**：尚无结构，从笔记/想法中挖出碎片素材 md；**明确拒绝**建大纲、定阶段 | `writing-fragments` | `../../writing-parts/writing-fragments/SKILL.md` |
| **exploit（推进）· 旅程路线**：素材已定，编排成逐拍解锁的 **beats 旅程** | `writing-beats` | `../../writing-parts/writing-beats/SKILL.md` |
| **exploit（推进）· 文章路线**：素材已定，逐段长成**成形文章**，每块形式当场论证 | `writing-shape` | `../../writing-parts/writing-shape/SKILL.md` |

**用户点名了成员**（如「走 beats」「用 fragments 挖一下」）→ 直接按表读取，不再分诊。

## 两组核心裁决

1. **`writing-beats` ↔ `writing-shape` 是并列路线，不是前后阶段**
   输入相同（一份只读素材 md）、目标不同：
   - 要读者沿一条路推进、每步解锁下一步的牵引感 → **`writing-beats`**。
   - 要一篇成形文章、段落/列表/表格/引用逐块成型 → **`writing-shape`**。
   定不了就问一句：「你要一条带节奏的旅程，还是一篇逐段成形的文章？」，**不要两条都加载**。
2. **`writing-fragments` →（`beats` / `shape`）的阶段边界是硬的**
   explore 阶段不建结构，exploit 阶段不再探索（素材文件只读）。手上已有素材时直接进 exploit，不必重跑 fragments。

## 兜底

素材路径或 exploit 路线不清时 → **先问用户一句**，不要硬猜、不要多线同时加载。

## 加载与路径契约

1. 选定成员后，**直接按上表路径读 `SKILL.md` 全文**再动手；不要用 Skill 工具调用已移出 `skills/` 的成员名。
2. 相对路径一律解析到该成员自身目录（`../../writing-parts/<成员>/`），而不是当前工作目录。
3. **先定路径再开工**：三个成员都要求在会话开始确认素材/产出文件路径并记住，分诊后先确认路径再执行。
4. 各成员硬约束照旧有效（`writing-fragments` 的领衔词优先；`writing-beats` 与 `writing-shape` 的 grounding 纪律）。本入口只做分诊，**不简化、不跳过**。

## 跨入口依赖

- `writing-fragments` 内部复用了 `../../grill-parts/grilling/SKILL.md` 的拷问原语，不要另写一套。
- 素材文件是 explore 与 exploit 之间唯一的交接物。

## 撤销

将 `../../writing-parts/<成员>/` 移回 `../<成员>/` 即可恢复为独立入口，无需改内容。
