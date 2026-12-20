# 本机适配说明（安装时自动生成）

本目录是官方 anthropics/skills 的 `pptx` 技能原样副本（19 个文件，SKILL.md 28364B），
由 DSH 在 2026-11-15 安装到用户技能根目录 `C:\Users\charl\.dsh\skills\pptx\`。

## 本机可用性

| 能力 | 状态 | 说明 |
|---|---|---|
| 文本提取 `scripts/slide_text.py` | 可用 | 纯 python-pptx，无需外部依赖 |
| 缩略图 `scripts/thumbnail.py` | **不可用** | 依赖 LibreOffice(`soffice`)，本机未安装 |
| `scripts/office/soffice.py` 相关校验 | **不可用** | 同上 |
| `html2pptx` 创建流程 | **不可用** | 依赖 Playwright + PptxGenJS + LibreOffice 渲染闭环 |
| python-pptx 直接生成 | 可用 | python-pptx 1.0.2 已就绪 |
| 真实渲染目检 | 可用（替代路径） | 本机装有 Microsoft Office 16，用 PowerShell COM 导出 PNG：`$app=New-Object -ComObject PowerPoint.Application` → `$p.SaveAs($dir,18)` |

## 建议做法

1. 在装好 LibreOffice 之前，**不要**走 SKILL.md 里的 html2pptx 主线；
   改为 python-pptx 生成 + COM 导出 PNG 目检。
2. 想恢复官方主线：安装 LibreOffice（提供 soffice），并按 SKILL.md 装 Node 侧
   `pptxgenjs` / `playwright`。
3. Word/Excel 同样可用 Word COM 导出 PDF 并用 `ComputeStatistics(2)` 数页数，
   这在没有 LibreOffice 时是最可靠的分页自检手段。
