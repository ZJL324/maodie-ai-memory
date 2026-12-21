# claude code

### MEM-AST-CC-001 Claude Code 本机配置 11 个文件，备份用 epoch 毫秒后缀
- 结论：config.json、settings.json、plugin-catalog-cache.json、.last-cleanup，以及 5 个 .claude.json.backup.<epoch-ms>。
- 证据：inventory claude：files=11。
- 来源：`C:\Users\Administrator\.claude\settings.json`（inventory.json: claude）

### MEM-AST-CC-002 Claude Code 目录含 projects / plugins / ide / sessions / backups
- 结论：projects 下按 cwd 转义为 `C--Users-Administrator`；plugins 下有 store。
- 证据：inventory claude.dirs_depth2。
- 来源：`C:\Users\Administrator\.claude\projects\C--Users-Administrator`（inventory.json: dirs_depth2）
