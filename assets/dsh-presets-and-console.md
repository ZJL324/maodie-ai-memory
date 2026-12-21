# dsh presets and console

### MEM-AST-PRE-001 agent 预设 14 个文件：1 个 agent + 5 个 worker + 备份
- 结论：根与 redteam/ unrestricted/ 两个子目录；agent.cordis.yml、preset.yml、worker-{recon,assess,vuln-scan,exploit,internal}.cordis.yml；5 个 .bak* 备份。
- 证据：inventory dsh_presets：files=14，.yml=9。
- 来源：`C:\Users\Administrator\.dsh\.agent-presets`（inventory.json: dsh_presets）

### MEM-AST-CON-001 maodie-console 是运行中的 SQLite 库
- 结论：console.db（约 5.5MB）带 -shm 与 -wal，说明进程正在写；备份前先 checkpoint，不要直接拷主文件。
- 证据：inventory dsh_maodie_console：3 文件，size_kb max 5576.0。
- 来源：`C:\Users\Administrator\.dsh\maodie-console\console.db`（inventory.json: dsh_maodie_console）
