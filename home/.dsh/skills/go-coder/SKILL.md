---
name: go-coder
description: "Go 的路由总技能：写、评审、调试、重构任何 Go 代码时先读这里，再按场景到 parts/ 读细项全文（风格、并发、设计模式、错误处理、性能、项目布局、结构体与接口、测试）。只要涉及 .go 文件、go.mod、goroutine、Go API 或 Go 测试就用它。"
---

# go-coder

Go 的唯一入口。先分诊，再读对应分件全文；分件在 `parts/` 下，**不能按名字单独调用**。

## 分件表

| 场景 | 读这个 |
|---|---|
| 总纲：多技能组合、定位该用哪几件 | `parts/golang-how-to/SKILL.md` |
| 风格：行宽与断行、变量声明、控制流、注释取舍 | `parts/golang-code-style/SKILL.md` |
| 并发：goroutine 生命周期与泄漏、channel/select、锁与原子、errgroup、流水线 | `parts/golang-concurrency/SKILL.md` |
| 设计模式：functional options、构造器、枚举、panic vs error、优雅关闭、超时重试 | `parts/golang-design-patterns/SKILL.md` |
| 错误：%w 包装、errors.Is/As、Join、自定义类型、slog、HTTP 中间件 | `parts/golang-error-handling/SKILL.md` |
| 性能：分配削减、内存布局、GC 调参、池化、缓存、热路径 | `parts/golang-performance/SKILL.md` |
| 布局：cmd/internal/pkg、模块与包命名、go.work、包与模块拆分 | `parts/golang-project-layout/SKILL.md` |
| 类型：组合嵌入、接口隔离、类型断言、tag、指针 vs 值接收者 | `parts/golang-structs-interfaces/SKILL.md` |
| 测试：表驱动、testify、并行、fuzz、goleak、快照、覆盖率、集成测试 | `parts/golang-testing/SKILL.md` |

## 骨架（每次动手前走一遍）

1. 认场景：新工程 / 改既有代码 / 评审 / 调试 / 排查性能，五类只取一个主场景。
2. 一次最多装载 3 个分件；两件说法冲突时，以 `golang-how-to` 的裁决为准。
3. 分件里的规则优先于你的默认写法，不要凭记忆写 Go 惯例。
4. 改完必须跑 `go build ./...` 与 `go test ./...`（或项目等价命令），把命令和输出贴进回答。

## 来源

原 9 个独立技能（`samber/cc-skills-golang` 体系 + 本机 `golang-how-to` 调度器），2026-12-14 合并进本技能。