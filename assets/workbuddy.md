# workbuddy

### MEM-AST-WB-001 WorkBuddy 项目记录 545 个文件，按 uuid 三件套命名
- 结论：每个会话三个文件：<uuid>.acp-session.json、<uuid>.jsonl、<uuid>.file-rollback.ndjson；另有 .txt 444 个。
- 证据：inventory wb_projects：files=545，exts .txt 444 / .json 36 / .jsonl 36 / .ndjson 29。
- 来源：`C:\Users\Administrator\.workbuddy\projects`（inventory.json: wb_projects）

### MEM-AST-WB-002 WorkBuddy 已有 1 条记忆文件
- 结论：84d0ab69-…-memory.md（0.2KB，标题 `# User Memory Profile` / `## Memory Block`）加一个 .bak 备份。
- 证据：inventory wb_memory：files=2。
- 来源：`C:\Users\Administrator\.workbuddy\memory\84d0ab69-38c8-4ba8-b036-a9b22592473d_memory.md`（observed）

### MEM-AST-WB-003 WorkBuddy 只装了 loomy 一个技能
- 结论：loomy/ 下 scripts 5 个 .py、assets、以及 _skillhub_meta.json 等 3 个 .json。
- 证据：inventory wb_skills：files=10。
- 来源：`C:\Users\Administrator\.workbuddy\skills\loomy\SKILL.md`（observed）
