# dsh sessions

### MEM-AST-SES-001 历史会话 82 个文件，主体是 zstd 压缩
- 结论：77 个 .zstd 会话文件 + 5 个修复前备份（headfix / brokenhead / stream / surface / title）。
- 证据：inventory dsh_sessions：files=82，exts_top .zstd=77，5 个 .bak-*。
- 来源：`C:\Users\Administrator\.dsh\sessions`（inventory.json: dsh_sessions）

### MEM-AST-SES-002 会话目录名是 cwd 转义 + session-<uuid>
- 结论：目录形如 `--C-Users-Administrator-Desktop-DSH--\session-<uuid>`，同一 cwd 的会话聚在一处；少量为裸 uuid。
- 证据：dirs_depth2 实测 20 个目录，其中 Desktop-DSH、Desktop-1、dsh 文件夹三类前缀。
- 来源：`C:\Users\Administrator\.dsh\sessions\--C-Users-Administrator-Desktop-DSH--`（inventory.json: dirs_depth2）

### MEM-AST-SES-003 会话体积长尾明显
- 结论：中位数 71KB、p90 3.1MB、最大 120MB——检索时先按目录定位再解压单个文件。
- 证据：size_kb median 71.3 / p90 3114.9 / max 120054.2。
- 来源：`C:\Users\Administrator\.dsh\sessions`（inventory.json: dsh_sessions.size_kb）
