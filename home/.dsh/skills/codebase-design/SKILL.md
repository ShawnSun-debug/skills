---
name: codebase-design
description: Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary.
disable-model-invocation: true
user-invocable: true
---

# Codebase Design

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Use this language and these principles wherever code is being designed or restructured. The aim is leverage for callers, locality for maintainers, and testability for everyone.

## Glossary

Use these terms exactly: don't substitute "component," "service," "API," or "boundary." Consistent language is the whole point.

**Module**: anything with an interface and an implementation. Deliberately scale-agnostic: a function, class, package, or tier-spanning slice. _Avoid_: unit, component, service.

**Interface**: everything a caller must know to use the module correctly: the type signature, but also invariants, ordering constraints, error modes, required configuration, and performance characteristics. _Avoid_: API, signature (too narrow, they refer only to the type-level surface).

**Implementation**: what's inside a module, its body of code. Distinct from **Adapter**: a thing can be a small adapter with a large implementation (a Postgres repo) or a large adapter with a small implementation (an in-memory fake). Reach for "adapter" when the seam is the topic; "implementation" otherwise.

**Depth**: leverage at the interface. The amount of behaviour a caller (or test) can exercise per unit of interface they have to learn. A module is **deep** when a large amount of behaviour sits behind a small interface, **shallow** when the interface is nearly as complex as the implementation.

**Seam** _(Michael Feathers)_: a place where you can alter behaviour without editing in that place; the *location* at which a module's interface lives. Where to put the seam is its own design decision, distinct from what goes behind it. _Avoid_: boundary (overloaded with DDD's bounded context).

**Adapter**: a concrete thing that satisfies an interface at a seam. Describes *role* (what slot it fills), not substance (what's inside).

**Leverage**: what callers get from depth. More capability per unit of interface they learn. One implementation pays back across N call sites and M tests.

**Locality**: what maintainers get from depth. Change, bugs, knowledge, and verification concentrate in one place rather than spreading across callers. Fix once, fixed everywhere.

## Deep vs shallow

**Deep module** = small interface + lots of implementation:

```
┌─────────────────────┐
│   Small Interface   │  ← Few methods, simple params
├─────────────────────┤
│                     │
│  Deep Implementation│  ← Complex logic hidden
│                     │
└─────────────────────┘
```

**Shallow module** = large interface + little implementation (avoid):

```
┌─────────────────────────────────┐
│       Large Interface           │  ← Many methods, complex params
├─────────────────────────────────┤
│  Thin Implementation            │  ← Just passes through
└─────────────────────────────────┘
```

When designing an interface, ask:

- Can I reduce the number of methods?
- Can I simplify the parameters?
- Can I hide more complexity inside?

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can be internally composed of small, mockable, swappable parts; they just aren't part of the interface. A module can have **internal seams** (private to its implementation, used by its own tests) as well as the **external seam** at its interface.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. If you want to test *past* the interface, the module is probably the wrong shape.
- **One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a seam unless something actually varies across it.

## Designing for testability

Good interfaces make testing natural:

1. **Accept dependencies, don't create them.**

   ```typescript
   // Testable
   function processOrder(order, paymentGateway) {}

   // Hard to test
   function processOrder(order) {
     const gateway = new StripeGateway();
   }
   ```

2. **Return results, don't produce side effects.**

   ```typescript
   // Testable
   function calculateDiscount(cart): Discount {}

   // Hard to test
   function applyDiscount(cart): void {
     cart.total -= discount;
   }
   ```

3. **Small surface area.** Fewer methods = fewer tests needed. Fewer params = simpler test setup.

## Relationships

- A **Module** has exactly one **Interface** (the surface it presents to callers and tests).
- **Depth** is a property of a **Module**, measured against its **Interface**.
- A **Seam** is where a **Module**'s **Interface** lives.
- An **Adapter** sits at a **Seam** and satisfies the **Interface**.
- **Depth** produces **Leverage** for callers and **Locality** for maintainers.

## Rejected framings

- **Depth as ratio of implementation-lines to interface-lines** (Ousterhout): rewards padding the implementation. We use depth-as-leverage instead.
- **"Interface" as the TypeScript `interface` keyword or a class's public methods**: too narrow: interface here includes every fact a caller must know.
- **"Boundary"**: overloaded with DDD's bounded context. Say **seam** or **interface**.

## Going deeper

- **Deepening a cluster given its dependencies**, see [DEEPENING.md](DEEPENING.md): dependency categories, seam discipline, and replace-don't-layer testing.
- **Exploring alternative interfaces**, see [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md): spin up parallel sub-agents to design the interface several radically different ways, then compare on depth, locality, and seam placement.

## Deepening scan（合并自 improve-codebase-architecture）

要在真实代码库里找「哪里该变深」时，跑这个流程，而不是泛泛重构。

### 1. 先缩范围（YAGNI）

顺着最近的提交历史找出热点（`git log --oneline`），把注意力先放在**近期真的在改**的文件；用户点名了模块或痛点就直接用他的方向。读这个区域的 `GLOSSARY.md` 与 `docs/adr/`，ADR 已经定过的不要再提。

### 2. 派子代理扫摩擦点

用新上下文的子代理走代码库，不套死板的启发式，只记录你实际感到的摩擦：

- 理解一个概念是否要在很多小模块之间来回跳？
- 哪里接口几乎和实现一样复杂（shallow）？
- 哪里为了「可测」抽了纯函数，真 bug 却藏在调用方式里（没有 locality）？
- 哪里紧耦合的模块把实现漏过 seam？
- 哪些地方没测试，或按现在的接口根本测不到？

对每个可疑对象做**删除测试**：删掉它，复杂度是消失还是转移到 N 个调用方？「转移到调用方」才是要的信号。

### 3. 出 HTML 报告再让用户挑

把候选写成自包含 HTML 到系统临时目录（`$TMPDIR`，回退 `/tmp`，Windows 用 `%TEMP%`），文件名带时间戳，打开后给用户绝对路径。每张卡写：Files、Problem、Solution、Benefits（用 locality / leverage 与测试改善来讲）、Before/After 图、Recommendation strength（`Strong` / `Worth exploring` / `Speculative`），报告结尾给 Top recommendation。样式与图形做法见 [references/HTML-REPORT.md](references/HTML-REPORT.md)。

**此时不要提接口方案。** 写完文件只问一句：这几个里你想看哪个？

### 4. 按 grill 走决策树

用户选定后读 `../grill/SKILL.md`，把约束、依赖、加深后的模块形状、seam 背后放什么、哪些测试能活下来逐轮问透；决定落地时按 `../domain-modeling/SKILL.md` 同步 `GLOSSARY.md` 与 ADR。

### 验收

- 每条建议都用 module / interface / depth / seam / adapter / leverage / locality 这套词，不换「component/service/API/boundary」。
- 报告是渲染过的 HTML，不是只存了 md。
- 用户挑定的那一条，有明确的 seam 位置与测试存活清单。
