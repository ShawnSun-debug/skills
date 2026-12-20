# DSH 团队工具与硬限制（真源：`@deepseek-ai/dsh-experimental-tool-agent-team`）

九个工具，Lead 与每个 teammate 都拿得到同样的集合。差异只在权限：`spawn_teammate` 与 `interrupt_agent` 仅 Lead 可用。

## 成员类

| 工具 | 参数 | 说明 |
|---|---|---|
| `spawn_teammate` | `name`（lower-kebab，必填）、`description`（职责，必填）、`prompt`（初始任务，必填）、`context`（`fresh`/`fork`，默认 `fresh`） | 仅 Lead。名字唯一且永久，失败也占用名字 |
| `list_agents` | 无 | 返回 `target` 与 `running`/`inactive`/`provisioning`/`failed` |
| `send_message` | `target`、`message` | 成功返回 `{sent:true}`，仅代表进收件箱 |
| `interrupt_agent` | `target` | 仅 Lead。停当前轮次，待处理收件箱保留 |
| `wait_agent` | `timeout_ms`（10 000–3 600 000，默认 30 000） | 只等团队变化；无人 running/provisioning 时立即 `noProgress` |

`target` 是消息和任务 `owner` 的通用标识，不是 session id。`lead` 也是一个合法 target。

## 任务类

**状态**：`pending` → `in_progress` → `completed`（可 `reopen` 回退）。

**`team_task_create`**：`subject`、`description`（均必填）、`blocked_by`（上游任务 id 数组）、`write_scopes`（工作区相对路径前缀数组）。创建出来的永远是 **unowned pending**。

**`team_task_list`**：`status`（`pending`/`in_progress`/`completed`）、`owner`（member target，或字面量 `unowned`）、`ready`（布尔）、`cursor`。返回含 readiness、owner、revision、blockers、write-scope 冲突警告。

**`team_task_get`**：`task_id`。取最新 revision 的地方。

**`team_task_update`**：`task_id`、`expected_revision`（CAS 前置条件，必填）、`action` ∈ `claim` / `release` / `edit` / `set_dependencies` / `complete` / `reopen` / `reassign` / `delete`，外加：

- `reassign` → `owner`
- `edit` → `subject`、`description`、`write_scopes`
- `set_dependencies` → `blocked_by`（**完整**列表，不是增量）

revision 过期直接报错，不覆盖。读最新再改，别原样重试。

## 插件硬限制（决定指挥半径）

| 限制 | 后果 | 对策 |
|---|---|---|
| 单进程、共享 checkout | 成员改文件立即互相可见，无 worktree/无文件锁 | 用 `write_scopes` 切干净，验收时自己看全量 diff |
| write scope 仅提示 | bash、formatter、代码生成器可绕过版本检查 | 把「禁止顺手 git checkout / 全局格式化」写进任务禁止项 |
| 不自动释放 owner | 不活动、中断、失败都不释放任务 | 收尾时手动 `complete` 或 `release` |
| roster 扁平不可变 | 不能嵌套团队、不能改名、删除或复用名字 | 起名带职责；需要第二层就自己再切任务 |
| 无发送重试与去重 | 显式重发会真的投递两次 | 卡住先 `interrupt_agent` 换指令，别回声式重发 |
| 任务 ready 不唤醒人 | 只有 `send_message` 能让 inactive 成员开跑 | 「等依赖」的成员必须由 Lead 主动叫醒 |
| 默认上限 | `maxMembers` 16、`maxTasks` 256、单条消息 65 536 字节 | 超过说明该拆成两轮，而不是一支超编团队 |

## 已知边界

- 完整 roster 与任务板会广播给每个已连接的浏览器，任务 `description` 不是私密区。
- 团队不保证跨重启的消息重投；未送达的排队消息会丢。
- 实验性包，契约可能变。写死在技能里的参数名如果失效，回读插件 README 校准。
