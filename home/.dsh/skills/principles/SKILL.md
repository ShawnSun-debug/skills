---
name: principles
description: "24 条工程原则的统一入口：一张总表按「什么时候该想起它」索引，每条全文在 parts/ 下。用于自查、评审、写代码前的取舍、复盘，或被其他技能按名字引用（principle-prove-it-works 之类）。"
---

# principles

24 条都是「一个判断的判据」，不是流程。**先按场景选一条读全文，再动手**；一次最多取两条，取多了等于没取。

## 总表

| 原则 | 什么时候想起它 | 读全文 |
|---|---|---|
| attack-the-premise | 同一前提下多个修复都失败时，把前提写下来直接检验 | `parts/attack-the-premise/SKILL.md` |
| boundary-discipline | 守卫集中在系统边界（CLI、配置、网络、外部 API），内部信任 | `parts/boundary-discipline/SKILL.md` |
| build-the-lever | 非一般工作先造工具（codemod/脚本/生成器），让它本身证明结果 | `parts/build-the-lever/SKILL.md` |
| encode-lessons-in-structure | 第二次写同一句指令时，把它变成 lint/类型/测试 | `parts/encode-lessons-in-structure/SKILL.md` |
| exhaust-the-design-space | 新交互或架构决定做 2–3 个竞争原型再比 | `parts/exhaust-the-design-space/SKILL.md` |
| experience-first | 产品与 UX 取舍优先用户愉悦，少而精胜过功能多 | `parts/experience-first/SKILL.md` |
| explain-the-number | 测量前、信数字前，先解释这个数字怎么来的 | `parts/explain-the-number/SKILL.md` |
| fix-root-causes | 顺症状追到系统第一次出错的地方，在那里修 | `parts/fix-root-causes/SKILL.md` |
| foundational-thinking | 写逻辑前先定核心类型与数据结构 | `parts/foundational-thinking/SKILL.md` |
| guard-the-context-window | 上下文将满时把批量活交给子代理，主线只留摘要 | `parts/guard-the-context-window/SKILL.md` |
| laziness-protocol | 重构时偏向删除与最小改动，别加抽象与层 | `parts/laziness-protocol/SKILL.md` |
| make-operations-idempotent | 命令与生命周期步骤要能重试并收敛到同一终态 | `parts/make-operations-idempotent/SKILL.md` |
| migrate-callers-then-delete-legacy-apis | 迁调用方与删旧 API 同一波做完 | `parts/migrate-callers-then-delete-legacy-apis/SKILL.md` |
| minimize-reader-load | 减少读者要追踪的层数与脑内隐形状态 | `parts/minimize-reader-load/SKILL.md` |
| model-the-domain | 写有状态逻辑或多处重复分支时，先建领域模型 | `parts/model-the-domain/SKILL.md` |
| never-block-on-the-human | 可逆工作别问「要不要做」，直接做并说明 | `parts/never-block-on-the-human/SKILL.md` |
| outcome-oriented-execution | 迁移朝目标架构收敛，不留平滑的中间态 | `parts/outcome-oriented-execution/SKILL.md` |
| prove-it-works | 宣布完成前在真实产物上验证，不看「应该」 | `parts/prove-it-works/SKILL.md` |
| redesign-from-first-principles | 新需求融入旧设计时先重设计，别硬塞 | `parts/redesign-from-first-principles/SKILL.md` |
| separate-before-serializing-shared-state | 并发写共享状态时先消除共享，再谈串行化 | `parts/separate-before-serializing-shared-state/SKILL.md` |
| sequence-verifiable-units | 多步工作切成每个都能收尾验证的小单元 | `parts/sequence-verifiable-units/SKILL.md` |
| subtract-before-you-add | 先删死代码与冗余校验，再加东西 | `parts/subtract-before-you-add/SKILL.md` |
| test-behavior-not-implementation | 断言用户能观察到的行为，不测实现细节 | `parts/test-behavior-not-implementation/SKILL.md` |
| type-system-discipline | 让非法状态不可表示 | `parts/type-system-discipline/SKILL.md` |

## 用法

1. **按症状选**：先看「什么时候想起它」，选最贴近当前处境的一条。
2. **读全文再执行**：总表只是索引，part 里的判据、反例与验收方式才算数。
3. **引用时写全名**：其他技能或回复里提到某条时用完整名（`principle-prove-it-works`），不要只写「证明一下」。
4. **不叠用**：两条原则打架时，按「能否在真实产物上验证」优先选更可验证的那条。

## 来源

24 条原为 pstack 的独立 `principle-*` 技能；2026-12-14 实体全文收进 `parts/`，`.agents` 的 24 个同名入口已删。