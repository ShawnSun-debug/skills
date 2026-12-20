---
name: visualization
description: "图表与图示的统一入口：数据图表（matplotlib/plotly、AntV）、信息图、架构/流程/时序/状态机/ER/Sankey/Wardley/UML 等图。用户要图、图表、可视化、信息图、示意图、架构图，或给文档/幻灯片/网页配一张图时用它。"
---

# visualization

要图先想清楚结论，再选工具；分件在 `parts/` 下，**不能按名字单独调用**。

## 分件表

| 要什么 | 读这个 |
|---|---|
| 数据图表的选型、配色、可访问性（Python: matplotlib/seaborn/plotly） | `parts/data-visualization/SKILL.md` |
| 快速出图，调 AntV API 生成柱/折/饼/散/雷达/桑基/流程等图片 | `parts/chart-visualization/SKILL.md` |
| 发布级信息图：21 种版式 × 22 种风格 | `parts/baoyu-infographic/SKILL.md` |
| 架构/流程/时序/状态机/ER/甘特/Sankey/Wardley/UML/泳道等 40+ 图种 | `parts/diagram-design/SKILL.md` |
| 手写 SVG 流程图，中日常用字排版 | `parts/svg-diagram/SKILL.md` |

## 骨架（每次先答这四问）

1. 读者是谁、图用在哪（文档 / 幻灯片 / 网页 / 聊天窗口）？
2. 这张图要证明的那一句结论是什么？写不出结论就先别画。
3. 数据型还是概念型：数据型先按 `data-visualization` 的选型表定图种；概念型从 `diagram-design` 的清单里挑。
4. 产出格式：PNG 给文档与幻灯片，SVG/HTML 给网页与需要缩放的场景。

## 验收

- 一眼能读出结论，不需要读图注猜。
- 有标签、单位、来源；不靠颜色单独编码信息。
- 生成后真的渲染出来看过（PNG 打开、HTML 截图），不是只写了代码。

## 来源

原 5 个独立技能（`baoyu-infographic`、`chart-visualization`、`data-visualization`、`diagram-design`、`svg-diagram`），2026-12-14 合并进本技能。