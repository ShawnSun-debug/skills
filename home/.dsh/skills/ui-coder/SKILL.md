---
name: ui-coder
description: "UI 实现的路由入口：从设计稿或组件代码重建界面（Rust egui 为主，含无 GPU 渲染诊断）、前端库选型、生成式 UI（OpenUI）。要搭或改界面、选前端库、接生成式 UI 时用它。"
---

# ui-coder

先定平台与框架，再选实现路径；分件在 `parts/` 下，**不能按名字单独调用**。

## 分件表

| 场景 | 读这个 |
|---|---|
| Rust egui：用 shadcn-egui 从 shadcn/网页设计重建 UI；无 GPU 时渲染慢、指针错位 | `parts/build-ui/SKILL.md` |
| 选库：数字框、OTP 输入、图表、命令菜单、虚拟列表、拖拽、toast、状态管理、样式方案 | `parts/pick-ui-library/SKILL.md` |
| 生成式 UI：OpenUI Lang、`@openuidev/*`、Gateway、Autofix、CLI | `parts/openui/SKILL.md` |

## 骨架

1. 平台与框架先定下来（egui / Web / 原生），这是架构决定，不是选库问题。
2. 有设计稿或参考页面：先抽布局与组件树，再写实现；没有参考就别假装复刻。
3. 渲染异常（慢、卡、指针不准）先按 `build-ui` 的诊断表排查，不要靠换库绕过。
4. 验收：跑一次构建（egui 用 `cargo check`/`cargo run`，Web 用项目命令），再看一眼真实渲染结果；交互路径手动走一遍。

## 来源

原 3 个独立技能（`build-ui`、`pick-ui-library`、`openui`），2026-12-14 合并进本技能。