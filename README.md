# 本机已安装技能库备份

这台 Windows 机器上用户已安装的 agent 技能库的私有备份。不包含 Deeper PTC / DSH 插件自带技能，不包含工作区、会话或个人凭据。

## 内容

| 原始位置 | 仓库内路径 | 文件数 | 字节数 |
| --- | --- | ---: | ---: |
| ~/.dsh/skills | `home/.dsh/skills/` | 1,218 | 42,391,853 |
| ~/.local/share/open-pstack/pstack | `home/.local/share/open-pstack/pstack/` | 228 | 1,842,412 |
| ~/.local/share/ego/ego-skills | `home/.local/share/ego/ego-skills/` | 10 | 72,605 |
| ~/.agents/skills (10 实体目录) | `home/.agents/skills/` | 260 | 16,967,147 |
| ~/.claude/skills (rust-anything) | `home/.claude/skills/` | 14 | 83,005 |
| ~/.config/opencode/skills (rust-anything) | `home/.config/opencode/skills/` | 14 | 83,005 |
| **合计** | | **1,744** | **61,440,027** |

共 1744 个文件、61,440,027 字节（约 58.6 MiB）。各技能目录如下：

- `home/.dsh/skills/`：46 个手装技能目录
- `home/.local/share/open-pstack/pstack/`：pstack 技能库整目录（skills、agents、hooks、脚本等）
- `home/.agents/skills/`：10 个实体技能目录
- `home/.local/share/ego/ego-skills/`：ego-browser 技能真实内容
- `home/.claude/skills/rust-anything/` 与 `home/.config/opencode/skills/rust-anything/`：两份内容相同的副本

## 入口与链接

仓库内 `home/` 对应原机器的 `C:\Users\charl\`（%USERPROFILE%）。

- `~/.agents/skills` 中有 28 个 junction/symlink：27 个指向 pstack 的各技能目录，1 个（`ego-browser`）指向 `~/.local/share/ego/ego-skills`。这些链接不重复复制目标内容，全部记录在 `links.json`。
- `~/.claude/skills/astryx` 指向 `~/.agents/skills/astryx`。
- `~/.config/opencode/skills/ego-browser` 指向 `~/.local/share/ego/ego-skills`。
- `~/.local/share/ego/ego-skills` 本身是一条 symlink 链：`~/.local/share/ego/active_version_dir` -> `C:\Program Files\Citro Labs\ego lite\Application\Current`（当时解析到 0.6.5.39），再指向 `...\ego-skills\ego-browser`。其真实内容已镜像到 `home/.local/share/ego/ego-skills/`。
- 恢复链接时，Windows 可用 `mklink /J` 或 `New-Item -ItemType Junction` 按 `links.json` 中的 `path` 与 `target` 重建；`target` 是仓库内路径，放置到 `%USERPROFILE%` 时把 `home/` 换成 `C:\Users\charl\`。

## 未包含（有意排除）

- Deeper PTC 内置技能（dsh-deeper-ptc 插件包 lib/skill/bundled-skills）
- DSH 及其它插件随包技能（profiles/desktop/node_modules 下，不复制）
- Gemini/Antigravity 内置技能（.gemini/antigravity/builtin/skills、.gemini/antigravity-cli/builtin/skills 等）与插件技能（.gemini/config/plugins/*/skills）
- Antigravity scratch 中的技能副本（.gemini/antigravity/brain/<session>/scratch/mattpocock-skills/skills，不是已安装技能库）
- ~/.dsh/skill-backups 历史技能备份（用户选择的范围不含此项）
- 空的用户目录 ~/.gemini/config/skills、~/.gemini/antigravity-cli/skills
- 工作区、会话、个人配置、系统与凭据文件

## 完整性

- `manifest.json` 记录每个文件的仓库内相对路径、字节数与 SHA-256。
- 上传前已按文件名与内容做凭据扫描，结果见本次备份的交付说明。
- 提交时使用 `* -text` 禁用换行转换，Git 中的文件字节与源文件一致。
- 验证：`git clone` 本仓库后，按 `manifest.json` 的 `files[].sha256` 逐个校验即可。
