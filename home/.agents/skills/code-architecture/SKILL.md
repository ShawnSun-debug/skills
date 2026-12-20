---
name: code-architecture
description: "Work on code structure, quality gates, debugging, and code review: define module interfaces, find deepening opportunities and locate seams; scan a codebase for deepening opportunities and get an HTML report; rate a module's maturity 0–4; enforce deep-module boundaries with dependency-cruiser; build or edit domain models (GLOSSARY.md, ADRs); review changes on two axes (Standards + Spec); install pre-commit gates; block dangerous git commands; diagnose hard bugs or regressions; resolve merge conflicts; migrate test `as` assertions to shoehorn; work test-first (TDD). Not for: UI feel review (use /design's emil-design-eng); motion review (use /motion's review-animations). Standalone siblings typed directly: /pr, /retro, /handoff. Use for: 重构, 代码结构, 模块接口, 接缝, 深化, 架构, 领域模型, GLOSSARY.md, ADR, 代码审查, code review, review, pre-commit, lint-staged, 依赖门禁, 排查, 诊断, debug, 合并冲突, 测试先行, TDD, refactor, architecture, module design, deep modules."
---

# /code-architecture — 代码结构、质量门禁与审查统一入口

**十二个成员，一个入口。** 收到任务**先分诊**，**再**按表读取对应 `SKILL.md` 全文（及伴生文档），严格按其标尺与输出格式执行。

> - **独立同族入口**（可直接手敲，不在本路由成员库）：`/pr`（写 PR 正文）、`/retro`（会话复盘）、`/handoff`（会话交接）。
> - **审查与域边界**：UI 手感审查去 `/design`，动效代码审查去 `/motion`；完整规则与全站路由见 [`../../BOUNDARIES.md`](../../BOUNDARIES.md)。
> - 成员全部存放在 `../../code-parts/`，**不要移回 `skills/`**。

## 分诊表（按动作）

### A · 整理代码结构与领域模型

| 你要做的动作 | 成员 | 完整指令读这里 |
|---|---|---|
| 定模块接口 / 找深化机会 / 定接缝 / 统一深模块词汇 | `codebase-design` | `../../code-parts/codebase-design/SKILL.md` |
| 扫全库找深化机会，输出可视化 HTML 报告（仅用户明确请求时执行） | `improve-codebase-architecture` | `../../code-parts/improve-codebase-architecture/SKILL.md` |
| 给单个模块评「成熟度 0–4」 | `module-maturity` | `../../code-parts/module-maturity/SKILL.md` |
| 用 `dependency-cruiser` 把深模块边界变成静态门禁（仅用户明确请求时执行） | `setup-ts-deep-modules` | `../../code-parts/setup-ts-deep-modules/SKILL.md` |
| 建或改领域模型：`GLOSSARY.md` / `GLOSSARY-MAP.md`、ADR | `domain-modeling` | `../../code-parts/domain-modeling/SKILL.md` |

### B · 审查代码

| 你要做的动作 | 成员 | 完整指令读这里 |
|---|---|---|
| 审一段变更（自某个 commit / branch / tag 起，Standards + Spec 双轴并行） | `code-review` | `../../code-parts/code-review/SKILL.md` |

### C · 防退化门禁

| 你要做的动作 | 成员 | 完整指令读这里 |
|---|---|---|
| 装 pre-commit 门禁（Husky + lint-staged + 类型检查 + 测试） | `setup-pre-commit` | `../../code-parts/setup-pre-commit/SKILL.md` |
| 拦住危险 git 命令（push / reset --hard / clean / branch -D） | `git-guardrails-claude-code` | `../../code-parts/git-guardrails-claude-code/SKILL.md` |

### D · 排查与修复

| 你要做的动作 | 成员 | 完整指令读这里 |
|---|---|---|
| 排查难缠 bug、报错或性能退化 | `diagnosing-bugs` | `../../code-parts/diagnosing-bugs/SKILL.md` |
| 解决进行中的 merge / rebase 冲突 | `resolving-merge-conflicts` | `../../code-parts/resolving-merge-conflicts/SKILL.md` |
| 把测试里的 `as` 类型断言迁到 `@total-typescript/shoehorn` | `migrate-to-shoehorn` | `../../code-parts/migrate-to-shoehorn/SKILL.md` |

### E · 测试驱动开发

| 你要做的动作 | 成员 | 完整指令读这里 |
|---|---|---|
| 测试先行地做功能或修 bug（红-绿-重构，Matt Pocock 版 TDD） | `tdd` | `../../code-parts/tdd/SKILL.md` |

> **易混提示**：`code-architecture` 是**路由入口**，`codebase-design` 是**深模块词汇表成员**；`skills/tdd` 是 `open-pstack` 软链，Matt Pocock 工程流请走上表 `../../code-parts/tdd/SKILL.md`。
>
> **用户点名了成员**（如「用 codebase-design」「跑 code-review」）→ 直接按表读取，不再分诊。

## 必须记住的成员特性

- **`codebase-design` 是词汇表，不是独立流程**：术语固定用 **module / interface / depth / seam / adapter / leverage / locality**，不要换同义词；做全库扫描时配 `improve-codebase-architecture`。
- **`module-maturity` 的 0–4 rubric 可跨项目迁移**：原文档示例指向「智能课表」仓库，换项目使用时只迁移 0–4 评分标尺并忽略原路径示例。
- **`improve-codebase-architecture` 与 `setup-ts-deep-modules` 仅在用户明确要求时执行**，不要顺手自动触发。

## 兜底

命中两条线且无法从动作判断（例如「帮我把这块理顺」——是先审查还是直接重构？）→ **问用户一句**（「你是想先审一遍问题，还是直接整理模块结构？」），不要硬猜、不要多线同时加载。

## 加载与路径契约

1. 选定成员后，**直接按上表路径读 `SKILL.md` 全文**再动手；不要用 Skill 工具调用已移出 `skills/` 的成员名。
2. **相对路径一律解析到该成员自身目录**（`../../code-parts/<成员>/`），不是当前工作目录。主要伴生文件：
   - `codebase-design/`：`DEEPENING.md`、`DESIGN-IT-TWICE.md`
   - `improve-codebase-architecture/`：`HTML-REPORT.md`
   - `domain-modeling/`：`ADR-FORMAT.md`、`GLOSSARY-FORMAT.md`
   - `setup-ts-deep-modules/`：`dependency-cruiser.config.cjs`
   - `tdd/`：`mocking.md`、`tests.md`
   - `diagnosing-bugs/` 与 `git-guardrails-claude-code/`：`scripts/`（跑脚本用绝对路径或先 `cd` 到该成员目录）
3. 各成员前置依赖与硬约束照旧有效（只读/只改边界、`code-review` 双轴报告格式、`diagnosing-bugs` 紧反馈环要求等）。本入口只做分诊，**不简化、不跳过**。

## 撤销

将 `../../code-parts/<成员>/` 移回 `../<成员>/` 即可恢复为独立入口，无需改内容。
