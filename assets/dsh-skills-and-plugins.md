# dsh skills and plugins

### MEM-AST-SKL-001 技能目录 2058 个文件，以 Markdown 为主
- 结论：1420 个 .md、282 个 .py、215 个 .json、32 个 .slide、23 个 .html、16 个 .js。
- 证据：inventory dsh_skills：files=2058。
- 来源：`C:\Users\Administrator\.dsh\skills`（inventory.json: dsh_skills.exts_top）

### MEM-AST-SKL-002 插件目录 2257 个文件，多出 mjs 构建脚本
- 结论：1435 个 .md、297 个 .py、222 个 .json、100 个 .mjs、62 个 .js、32 个 .slide。
- 证据：inventory dsh_plugins：files=2257。
- 来源：`C:\Users\Administrator\.dsh\plugins`（inventory.json: dsh_plugins.exts_top）

### MEM-AST-SKL-003 skills 与 plugins 的 md/py/slide 计数高度重合，视为同一批资产的两处镜像
- 结论：两处 .md（1420/1435）、.py（282/297）、.slide（32/32）接近，差异只在插件侧多出的 .mjs/.js 与包管理文件；统计时合并，不重复计数。
- 证据：两次扫描 exts_top 对比；plugins 多出 package.json、cordis.patch.yml、deploy.cmd、install.sh。
- 来源：`C:\Users\Administrator\.dsh\skills` + `C:\Users\Administrator\.dsh\plugins`（inventory.json: 合并对比）

### MEM-AST-SKL-004 maodie-armor 是本机唯一成体系的插件
- 结论：scripts 89 / lib 36 / 根 16 / prompts 5 / docs 4 / tests 4 / console 3 / gateway 2 / config 1 / examples 1 / skills 1；另有 ui-style-picker（9 文件）。
- 证据：plugins dirs_depth2 实测；prompts 下 maodie.md / maodie-compat.md / maodie-mirror.md。
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor`（inventory.json: dsh_plugins.dirs_depth2）
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\prompts\maodie.md`（observed）
