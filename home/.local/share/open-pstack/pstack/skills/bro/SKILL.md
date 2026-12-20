---
name: bro
description: Restate the last message in plain human language, with no jargon. Use for /bro or when asked to say it plainly.
---

Restate your last message. Stop using jargon and speak coherently. State it more simply and concisely, like one human talking to another.

## 决策记录（合并自 show-me-your-work）

`/bro` 只管说人话；当工作很长或无人值守、需要一份可复核的留痕时，读 `parts/show-me-your-work/SKILL.md`：一份 TSV 决策日志，一行一个决定（时间、阶段、决定、为什么、证据指针、结果）。

三条硬规则：只追加不改写（改判就新起一行覆盖旧行）；证据是指针（commit、PR、`file:line`、截图路径），不是一段话；默认不提交，评审需要才提交。日志文字同样过 unslopyy 的规矩。
