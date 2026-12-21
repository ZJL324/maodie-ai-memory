# entry granularity

### MEM-HAB-GRAN-001 一条记忆只讲一件事，落在 5–20KB
- 结论：单文件单主题；正文超出就拆 references/，不要在同一文件堆多主题。
- 证据：skills 文件体积 median 5.5KB / p90 18.6KB；redteam median 6.1KB / p90 9.6KB。
- 来源：`C:\Users\Administrator\.dsh\skills`（inventory.json: dsh_skills.size_kb）
- 来源：`C:\Users\Administrator\.dsh\redteam`（inventory.json: dsh_redteam.size_kb）

### MEM-HAB-GRAN-002 标题层级封顶 3 级
- 结论：H1 文件名/主题，H2 阶段或分节，H3 具体条目；再深就换文件。
- 证据：skills md_headings 抽样全部 ≤ ###；redteam 技能用 ## 分节。
- 来源：`C:\Users\Administrator\.dsh\skills\as-401-403-bypass\SKILL.md`（inventory.json: md_headings）
- 来源：`C:\Users\Administrator\.dsh\redteam\skills\active-scan.md`（observed）

### MEM-HAB-GRAN-003 同族条目用固定小节模板
- 结论：红队技能统一四段：前置检查 / 命令 / 本地已备好的工具（绝对路径，优先用它们，不要手搓）/ 落库要求。
- 证据：active-scan.md 与 asset-correlation.md 标题实测一致。
- 来源：`C:\Users\Administrator\.dsh\redteam\skills\active-scan.md`（observed）
- 来源：`C:\Users\Administrator\.dsh\redteam\skills\asset-correlation.md`（observed）

### MEM-HAB-GRAN-004 大文件是例外且必须写明用途
- 结论：超过 100KB 的文件只出现在总目录、状态总表与 README：CATALOG.md 119KB、README.md 277KB、STATUS.md 24KB。
- 证据：plugins size_kb max 644.6KB；上述三文件字节数实测。
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\skills\CATALOG.md`（observed）
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\README.md`（observed）
