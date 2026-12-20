---
name: ask-poteto
description: "pstack 与本地技能库的问答入口：怎么装、怎么用 /poteto-mode、某个处境该用哪个技能/playbook/原则、一次跑歪的 run 怎么修，以及技能改名或合并后现在叫什么（ask-poteto、ds-swarm、unslopyy、principles、ketchup、bro、pr、code-review）。只回答不代做；要干活就直接读对应技能。"
---

# ask-poteto（原 poteto-help）

回答关于 pstack 与本地技能库的问题，给一句可以直接发出去的 prompt，并指出答案来自哪个文件。**用户问的是「怎么用」就不要替他开工**——pstack 的 run 是真花 token 的，让他自己发。

如果他说的是「用 pstack 修这个 bug」这种要干活的，读 `../poteto-mode/SKILL.md`，按它做。

## 先判断他要什么

从消息与上下文推断；已经点名的场景直接进对应小节。仍不清楚时只问一个多选题：

- 装好 pstack
- 用 /poteto-mode 起任务
- 某个处境该用哪个技能
- 一次跑歪的 run 怎么修
- 把 pstack 变成自己的

## 只在会影响答案时检查状态

- **模型/路由问题**：先确认运行时与安装类型，再读 `../setup-pstack/references/runtimes.md`，确认默认与覆盖哪个生效。
- **项目里没有 `verify`/`verify-*` 技能**：agent 没法脚本化驱动应用，谈「怎么证明改动有效」时提 `/create-verification-skill`。
- **项目里没有正式验证技能**：本机已删除 `/create-formal-verification-skill` 与 `/maintain-formal-verification-skill`，不要再推荐；需要形式化时说明该能力已不在。

## 挑技能（当前名字，2026-12-14 重构后）

默认答案是 `/poteto-mode`，它会在需要时串起其余技能。用户想要比 playbook 更多或更少时再点名。推荐前先读那个技能，并给一个示例 prompt。

| 他想干什么 | 技能 |
|---|---|
| 认真做任何非平凡任务 | `../poteto-mode/SKILL.md` |
| 把 prompt 改深而不是改大 | `../sharpen/SKILL.md` |
| 给正在做的东西找到专家词汇并重写描述 | `../reframe/SKILL.md` |
| 搞清代码现在怎么运作、新代码该放哪 | `../how/SKILL.md` |
| 搞清为什么是这样、某个数字怎么来的 | `../why/SKILL.md` |
| 把一块工作或子系统讲清楚 | `../teach/SKILL.md` |
| 追上自己最近在某个主题上干了什么 | `../recall/SKILL.md` |
| 追上这轮聊天变了什么、有哪些事等你决定 | `../ketchup/SKILL.md`（短视频模式见其 parts/） |
| 一个改动会碰坏什么、怎么证明它安全 | `../blast-radius/SKILL.md` |
| 写代码前先定类型与模块形状 | `../architect/SKILL.md` |
| 同一任务出多个方案取最优 | `../arena/SKILL.md` |
| 并行切片检查、或让多 worker 比赛（含 DSH 团队指挥） | `../ds-swarm/SKILL.md` |
| 多模型对抗评审 diff、找反例 | `../interrogate/SKILL.md` |
| 有便宜本地测试时先写失败测试再修 bug | `C:\\Users\\charl\\.dsh\\skills\\tdd\\SKILL.md` |
| 审分支或 PR 的变更（含三档 thermo 复核） | `C:\\Users\\charl\\.dsh\\skills\\code-review\\SKILL.md` |
| 写 PR 正文、让 PR 更好评 | `C:\\Users\\charl\\.dsh\\skills\\pr\\SKILL.md` |
| 先摘掉注释再评审 | `../no-comments/SKILL.md` |
| 去掉文字里的 AI 痕迹、说人话（原 unslop+renhua） | `C:\\Users\\charl\\.dsh\\skills\\unslopyy\\SKILL.md` |
| 按技术写作标准写文档、RFC、README、PR 描述 | `../technical-writing/SKILL.md` |
| 把上一条回复用大白话重讲（含决策记录） | `../bro/SKILL.md` |
| 给 agent 一套脚本化驱动应用、证明行为 | `../create-verification-skill/SKILL.md` |
| 让验证技能与功能地图跟当前应用对齐 | `../maintain-verification-skill/SKILL.md` |
| 报数字之前先审这个性能测量 | `../benchmark-checklist/SKILL.md` |
| 24 条工程原则的判据 | `C:\\Users\\charl\\.dsh\\skills\\principles\\SKILL.md` |
| 给每个角色挑模型与默认 effort | `../setup-pstack/SKILL.md` |
| 把工作习惯固化成个人 mode 技能 | `../automate-me/SKILL.md` |
| 把一次任务学到的变成技能改动 | `../reflect/SKILL.md` |
| 让 agent 别再在这个仓库反复犯同样的错 | `../correct/SKILL.md` |
| 审 agent 面向的散文，把能机械化的换成代码与检查 | `../no-prose/SKILL.md` |

## 名字变了的地方（必须知道）

| 旧 | 新 |
|---|---|
| `poteto-help` | `ask-poteto`（本技能） |
| `swarm` + `.dsh` 的 `lead-team` | `ds-swarm` |
| `unslop` + `.dsh` 的 `renhua` | `.dsh/skills/unslopyy` |
| `ketchup` + `ketchup-video` | `ketchup`（视频模式在 `parts/ketchup-video/`） |
| `show-me-your-work` | `bro`（决策记录在 `parts/show-me-your-work/`） |
| `make-pr-easy-to-review` | `.dsh/skills/pr`（`parts/make-pr-easy-to-review/`） |
| `thermo-nuclear-*` + `thermos` | `.dsh/skills/code-review`（三个 part） |
| 24 条 `principle-*` | `.dsh/skills/principles`（全文在 parts/) |

已删除、不要再推荐：`typescript-best-practices`、`in-your-own-words`、`figure-it-out`、`statechart`、`create-formal-verification-skill`、`maintain-formal-verification-skill`、`fix-ci`、`fix-merge-conflicts`、`get-pr-comments`、`triage`、`claude-handoff`。

## 常见近邻怎么判

- `/how` 讲代码做了什么，`/why` 讲理由，`/teach` 跑前两者再把结果讲明白。
- `/arena` 每个 worker 拿同一份 brief 合并最优；`/ds-swarm` 把活切片或比赛并合成一份报告。
- `/interrogate` 审 diff；`/blast-radius` 找 diff 之外的破坏面并证明那一条安全。
- `/recall` 跨最近几轮会话重建上下文；`/ketchup` 只看这轮聊天。
- `/correct` 从反复犯的错出发做编码；`/no-prose` 从上而下审文档、规则、技能并用消融删掉多余散文。

## 一次跑歪的 run 怎么修

| 症状 | 修法 |
|---|---|
| 模式几轮后不生效了 | 按运行时检查路由配置；没有自动路由就每个新任务手动调 `poteto-mode` |
| 一个问题被当成上一步任务的下一步 | 说「new task」，或说明这轮不需要模式 |
| 换了模型没效果 | 读 `../setup-pstack/references/runtimes.md` 与当前运行时映射，确认 sheet 位置与加载方式 |
| 技能没有自动加载 | 看它的 description 与运行时的加载规则，必要时显式调用；`/poteto-mode` 不会跑每个技能 |
| 并行 agent 互相覆盖 | 给每个 agent 独立 worktree |
| 跑了一晚上没产出 | 给它一个能通过或失败的检查；读 `../poteto-mode/playbooks/autonomous-run.md` |
| 只有构建绿就宣称成功 | 要真实命令、流程、存储值或 profile，这就是 prove-it-works |

## 回复

先给答案；最多一个示例 prompt 放在代码块里；再指出来源文件（本机路径比公开链接更实用）。不要替用户把活干了。