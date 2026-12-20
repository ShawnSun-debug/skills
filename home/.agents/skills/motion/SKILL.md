---
name: motion
description: "Write and judge motion: build web animations, transitions and micro-interactions that make components feel alive; implement gestures, bottom sheets, screen transitions, press feedback and haptics in React Native / Expo; critique one specific existing animation; audit a whole codebase's motion and get a prioritised improvement plan; find where motion is worth adding (and get it vetoed where it is not); look up the name of an effect you cannot describe; or produce a finished motion film — a 10–60s promo, launch teaser, narrated product demo — exported as MP4/GIF. Use for: 动效, 动画, 过渡, 微交互, 手势, 弹簧, 缓动, 曲线, 节奏, Expo, Reanimated, 审动效, 动效审计, 该不该动, 找动效机会, 这个叫啥, 成片, 宣传片, 发布视频, 产品演示, 15秒视频, 配音, 字幕, 导出MP4, GIF, animation, motion, transition, micro-interaction, spring, easing, audit motion, promo, launch video."
---

# /motion — 动效的实现、审查与成片统一入口

**七个成员，一个入口。** 收到任务**先分诊**，**再**读对应成员的 `SKILL.md` 全文，按其标尺执行。

> - **与 `/design` 的边界**：动效原则与手感标尺在 `/design` 的 `apple-design`；成片与页面动效代码/审查在本入口。完整规则见 [`../../BOUNDARIES.md`](../../BOUNDARIES.md) 的「一、动效 vs 设计」。
> - 成员全部存放在 `../../motion-parts/`，**不要移回 `skills/`**。

## 分诊表（按动作，不按话题）

| 你要做的**动作** | 成员 | 完整指令读这里 |
|---|---|---|
| **出成片**：10–60s 动效短片、宣传片、发布预告、带解说与字幕演示，导出 MP4/GIF | `onetake` | `../../motion-parts/onetake/SKILL.md` |
| **动手写** Web 动画：加过渡、微交互、让组件有生命感 | `animate` | `../../motion-parts/animate/SKILL.md` |
| **动手写** Expo / React Native 动效：手势、底部弹层、转场、触觉 | `animate-expo` | `../../motion-parts/animate-expo/SKILL.md` |
| **审一处**已有动效：评判某段动效代码 | `review-animations` | `../../motion-parts/review-animations/SKILL.md` |
| **审计整个代码库**动效：输出优先级审计与实现计划 | `improve-animations` | `../../motion-parts/improve-animations/SKILL.md` |
| **找机会**：判断哪里值得加动效（并否决不该动的） | `find-animation-opportunities` | `../../motion-parts/find-animation-opportunities/SKILL.md` |
| **问名字**：不知道某个动效术语叫什么 | `animation-vocabulary` | `../../motion-parts/animation-vocabulary/SKILL.md` |

**判据是动作，不是话题。**「加个过渡」→ `animate`；「这个过渡对不对」→ `review-animations`；「整个 App 动效怎么改」→ `improve-animations`；「要一条能发的片子」→ `onetake`（风格词不改变产线）。

**用户点名了成员**（如「用 animate」「用 onetake」）→ 直接按表读取，不再分诊。

## 只读纪律（硬约束）

- `review-animations`、`improve-animations`、`find-animation-opportunities` 三个**明确只读**：只产出评判、审计清单与实现计划，**不得顺手改源码**；要改代码必须先问并获批。
- `improve-animations` 与 `find-animation-opportunities` 要主动**否决不该动的**，不要只堆建议。

## 兜底

- 命中两个动作且分不清（如「让页面更有生气」——直接加动效还是先找机会？）→ **问用户一句**，或先走最小代价的只读 `find-animation-opportunities`，不要多线同时加载。
- 分不清**成片**与**页面内动画** → 问一句：「你要的是一条能发的成片，还是页面里把这个交互做动？」

## 加载与路径契约

1. 选定成员后，**直接按上表路径读 `SKILL.md` 全文**再动手；必要时继续读伴生文件。
2. **相对路径一律解析到该成员自身目录**（`../../motion-parts/<成员>/`），不是当前工作目录：
   - `animate/` 与 `animate-expo/`：`RECIPES.md`
   - `review-animations/`：`STANDARDS.md`
   - `improve-animations/`：`AUDIT.md`、`PLAN-TEMPLATE.md`
   - `onetake/`：`lib/motion.js`、`scripts/`、`references/`、`templates/`（跑脚本用绝对路径或先 `cd` 到该成员目录）
3. 各成员硬约束照旧有效（`animate` 的「该不该动」门槛、禁止自创曲线、`prefers-reduced-motion` 与 hover 门控；`onetake` 的 8 步协议与验收 oracle）。本入口只做分诊，**不简化、不跳过**。

## 撤销

将 `../../motion-parts/<成员>/` 移回 `../<成员>/` 即可恢复为独立入口，无需改内容。
