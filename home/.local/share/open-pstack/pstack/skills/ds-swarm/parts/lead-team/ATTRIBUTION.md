# 来源与取舍

本技能的入口（SKILL.md）是重写的，不是任何一份的删改版。原文逐字放在 `references/sources/`，只作溯源和深挖用，加载优先级最低。**入口与原文冲突时，以入口为准。**

## 采用

| 来源 | 安装量 | 拿走了什么 |
|---|---|---|
| `addyosmani/agent-skills` → `planning-and-task-breakdown` | 84.3K | 早期贡献了垂直切片与任务分档；**现已被本地 `/to-tickets` 取代**（切片尺子只留一把），入口只保留检查点、风险前置与规模纪律 |
| `addyosmani/agent-skills` → `context-engineering` | 84.3K | 任务边界重启、离开前持久化五件、新会话先读事实、selective include 打包 |
| `chrisbanes/skills` → `subagent-delegation` | 228 | 按能力选人、不按人设写简报；独立任务并行、依赖才排队并点名；证据先于接受；ship / fix-first / rethink 判定；返修交回原 owner；不重复充分验证 |

安装量低不等于内容旧——`subagent-delegation` 是全批里最新的一份，所以采用它也说明了一件事：**按内容选，不按排名选**。

## 不采用

| 来源 | 为什么不采用 |
|---|---|
| `stablyai/orca` → `orchestration`（362K） | 仓库超 50MB 拉不下来；而且它的技能是自家桌面 App / CLI 的操作手册（同类还有 jira、linear、emulator），不是通用指挥方法 |
| `wshobson/agents` → `workflow-orchestration-patterns`（12.9K） | 讲的是 Temporal 分布式工作流（workflow/activity 分离、确定性约束），与智能体调度不是同一层问题 |
| `getcargohq/cargo-skills` → `cargo-orchestration`（12.4K） | Cargo 这个厂商 CLI 的命令手册，绑定他的 action/run 概念 |
| `langchain-ai/langchain-skills` → `deep-agents-orchestration`（17.2K） | 已退役，正文只剩一句「去装 langchain-build-agent」。它躺在 `skills/.legacy/` 里，这本身就是信号 |

## 故意丢掉的部分（不符合当前模型水平）

这些在原文里还有，但**没有进入口**，因为它们是在补模型的短板，而不是在给判断依据：

1. **分步动作指令**（「第一步先读，第二步再写」）——有判断力的模型被这么指挥只会照做，不会替你想。入口改成给判断标准和证据要求。
2. **人设式简报**（「你是一位严格的高级评审员」）——人设不增加检查项，只增加表演。入口改成列具体检查与证据来源。
3. **机械的会话重启阈值**（按 token 数切）——真正的重启点是任务边界，与 token 无关。
4. **重复验证纪律缺失时的「都再跑一遍」**——充分验证过且代码没变时不重跑，只在证据缺失或代码变动时重跑。
5. **把队友当执行单元的组合式任务**（一次塞三个目标）——入口改成一次一个可交付结果。

## 许可

原文版权归各自作者，许可随上游仓库（`addyosmani/agent-skills`、`chrisbanes/skills`）；本目录仅作本地溯源副本留存，未改动内容。
