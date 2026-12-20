# 编队模板与话术

## 三套编队

### A. 审计 → 实施（最稳）

```text
task-1 审计（owner: auditor，write_scopes: ["notes/**"]）
task-2 实施（owner: fixer，blocked_by: ["task-1"]，write_scopes: ["src/**"]）
```

审计者只读代码、只写 `notes/audit.md`；实施者等 task-1 完成才开跑，读笔记当输入。两份独立上下文，不撞车、不继承偏见。

### B. 并行探索 → Lead 收敛

```text
task-1/2/3 三个方案，各占 write_scopes: ["notes/sol-a/**"] 等
Lead 读完三份笔记拍板 → task-4 实施选中方案
```

只产方案不碰主代码。不要让三个人同时改 `src/`。

### C. 做 + 挑刺（对抗式）

```text
task-1 builder 拥有 src/**
task-2 reviewer 拥有 notes/review.md，context=fork
```

reviewer 用 `fork` 才知道你刚做了什么决策；冲突由 Lead 终裁，别让两人直接在代码上互相覆盖。

## 任务卡模板

```text
subject: 用户能注册（schema+API+UI）
目标: 一句话
验收证据:
  - pnpm test tests/auth 0 fail
  - 手动 curl POST /register 返回 201 且库里有记录
边界: write_scopes=["src/auth/**", "tests/auth/**"]；不要动 src/lib/validation.ts
交付形态: 改代码；回传改动文件列表 + 上面两条命令的真实输出
```

档位自检：验收标准 > 3 条 / 标题含「和」/ 跨两个不相干子系统 → 拆掉。

## 派活信模板

```text
任务 {id}「{标题}」已派给你。
1. 先 team_task_get("{id}")，读验收证据
2. 只写 {scope}，其他文件只读
3. 做完 claim → complete，回传：结论 / 改动文件 / 命令与输出 / 没验证的部分
4. 做不完或发现需求矛盾，先 send_message 报阻塞，别自行扩范围
```

独立的任务并行派；有共享文件、共享契约、或明确先后时才排队——并且把那个依赖点名说出来。

## 验收判定表

| 判定 | 什么时候给 | 下一步 |
|---|---|---|
| `ship` | 证据齐全、跑过验收命令、无越界改动 | `complete`，进汇报 |
| `fix-first` | 方向对但有具体问题 | 列出问题清单交回**原 owner**，别换人 |
| `rethink` | 方向错、或改了不该改的 | `reopen` 任务，重写验收证据再派 |

判定要附证据行：命令 + 输出关键行 + 文件路径。没有证据的 `ship` 等于没验。

## 收尾对账清单（Lead 自用）

- [ ] 每条 `completed` 都对得上具体证据（文件变了 / 测试过了 / 报告有结论）
- [ ] 没有残留 `in_progress`（`complete` 或 `release`）
- [ ] 看过全量 diff，不只读队友摘要
- [ ] 在合并状态下跑过一次验收命令，记下真实输出
- [ ] `write_scopes` 重叠处逐一确认没互相覆盖
- [ ] 汇报写明「没验的部分」，不含糊带过

## 一句话分诊

- 一块能干完 → 自己干
- 能切两块且不共享文件 → 团队
- 切不动但体量大 → 单个 `subagent`
- 需要长期战略与排期 → 配合 `chief-of-staff`（它管战略，本技能管这支团队的日常指挥）
