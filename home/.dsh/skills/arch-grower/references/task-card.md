# export-task 任务卡字段

`arch export-task --node <id>` 产出一张卡，`apply-receipt` 收回执。卡片是主对话与实现代理
之间**唯一**的正式契约载体——卡里的约束是硬约束，不要靠对话转述。

字段名容易猜错：契约在 `input_contracts` / `output_contracts`，不在 `in_contract` / `out_contract`。

| 字段 | 类型 | 内容 |
| --- | --- | --- |
| `worker_instruction` | string | 给实现代理的总指令（读卡、边界、交付要求） |
| `target_node` | object | 节点本体：`id`/`label`/`status`/`type`/`spec`/`file_path`/`last_tag`/`role`/`impl`/`verify`/`refs` |
| `input_contracts` | array | 上游给它的数据形状 |
| `output_contracts` | array | 它要产出的数据形状（下游按这个写代码） |
| `global_facts` | array | 作用于所有节点的硬约束（GT-xx），**必须遵守** |
| `node_facts` | array | 仅作用于本节点的约束 |
| `graveyard` | array | 已废弃方案，避免实现方重走 |
| `open_items` | array | 本节点相关的待办（字符串） |
| `blocking_globals` | array | 阻塞性待办；非空时说明该节点还不该开工 |
| `receipt` | object | 回执模板：`{"node","impl","verify","files":[],"tests":[],"notes"}` |

## 读卡的三个要点

1. **先读 `blocking_globals`**：非空说明缺前置事实（如基线未测），此时开工等于白干。
2. **`input_contracts`/`output_contracts` 是代码契约**：实现方不得自行改名、增删字段；
   确需变更要在回执的 `notes` 里写明并由主对话决定是否 `set-edge-contract`。
3. **`receipt.files` 与 `receipt.tests` 会被逐条核验**（文件存在、测试函数存在），
   任一不符 `apply-receipt` 整体拒收。所以 `tests` 要写 `相对路径::测试函数名`，
   不要写测试文件里并不存在的名字。

## 回执示例

```json
{
  "node": "render_trunk",
  "impl": "built",
  "verify": "unit",
  "files": ["crates/dsh-render/src/lib.rs", "crates/dsh-render/src/block.rs"],
  "tests": ["crates/dsh-render/src/block.rs::dirty_block_only_relayouts_itself"],
  "notes": "cargo test --workspace: 12 passed / 0 failed"
}
```

## 卡片落盘与编码

`export-task` 的输出会带中文，落盘一律 UTF-8 无 BOM：

```powershell
$txt = python .arch/scripts/arch_cli.py export-task --node <id> 2>&1 | Out-String
[IO.File]::WriteAllText("docs\plans\tasks\<id>.card.json", $txt, [Text.UTF8Encoding]::new($false))
```

不要用 `>` 重定向：本机 pwsh 会写成 UTF-16LE，下游 `ConvertFrom-Json` 直接失败。
