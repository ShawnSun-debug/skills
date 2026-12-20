# 来源

这个技能把五份现成的写作技能合成一个入口：规则合并在 `SKILL.md`，原件逐字副本放在 `references/`，需要细节时按 `SKILL.md` 的分诊表取用。

| 目录 | 上游 | 检索时的安装量 | 管什么 |
|---|---|---|---|
| `references/shuorenhua/` | `mrgediao/shuorenhua@shuorenhua` | 2.5K | 中文审稿与去 AI 味，保真边界最细 |
| `references/no-ai-slop/` | `petergyang/no-ai-slop` | 33.6K | 英文去 AI 味，含检测模式与自检 |
| `references/writing-clearly-and-concisely/` | `softaworks/agent-toolkit@writing-clearly-and-concisely` | 4.4K | 句子层清楚简洁（Strunk） |
| `references/dbs-plain-writing/` | `dontbesilent2025/dbskill@dbs-plain-writing` | 4.3K | 平铺直叙、去营销腔，ASD-STE100 原则 |
| `references/ljg-writes/` | `lijigang/ljg-skills@ljg-writes` | 6.7K | 中文长文成文流程 |

README 那一支没有并进来：本机已有 `readme` 技能（`/root/.agents/skills/readme/`），包含结构、voice、模板与视觉工序，`SKILL.md` 里直接指向它，避免两份规则各自漂移。

需要恢复原件时：`npx skills add mrgediao/shuorenhua@shuorenhua -g -y`，其余按上表同样替换即可。
