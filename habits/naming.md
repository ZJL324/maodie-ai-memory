# naming

### MEM-HAB-NAME-001 目录与文件用英文 kebab-case
- 结论：技能、脚本、文档一律小写连字符：active-scan.md、fscan-intranet.md、dir-bruteforce.md。
- 证据：redteam/skills 23 个文件名全部 kebab-case；skills 抽样 364 个 cjk=0、numbered=0。
- 来源：`C:\Users\Administrator\.dsh\redteam\skills`（inventory.json: names_sample）
- 来源：`C:\Users\Administrator\.dsh\skills`（inventory.json: dsh_skills.naming）

### MEM-HAB-NAME-002 规范类文件名全大写
- 结论：约定性入口文件用全大写：SKILL.md、AGENTS.md、README.md、CONTRIBUTING.md、LICENSE、THIRD-PARTY-NOTICES.md、RELEASE-v3.14.15.md。
- 证据：skills 与 plugins 的 names_sample 中 SKILL.md/README.md/AGENTS.md/LICENSE 反复出现。
- 来源：`C:\Users\Administrator\.dsh\skills\aboutsecurity\SKILL.md`（observed）
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\AGENTS.md`（observed）
- 来源：`C:\Users\Administrator\.dsh\aboutsecurity-resources\CONTRIBUTING.md`（observed）

### MEM-HAB-NAME-003 内部件与草稿件用下划线或点前缀
- 结论：不对外承诺的检查脚本、临时产物、缓存目录加前缀：_smoke.mjs、_boot-check.mjs、_limits.out.txt、_refusals.txt、_meta.yaml、_skillhub_meta.json、.scratch/、_kx_clean/。
- 证据：plugins 抽样 25 个文件名中 underscore_prefix=5；工作区 dirs_depth2 含 `.scratch`、`_kx_clean`。
- 来源：`C:\Users\Administrator\.dsh\plugins\ui-style-picker\_smoke.mjs`（inventory.json: names_sample）
- 来源：`C:\Users\Administrator\Desktop\DSH\_kx_clean`（inventory.json: workspace_dsh.dirs_depth2）

### MEM-HAB-NAME-004 用域前缀和角色编号分层
- 结论：同类条目用前缀分域、按角色编号：as-ctf-pwn / as-redis-attack；worker-recon / worker-assess / worker-vuln-scan / worker-exploit / worker-internal。
- 证据：skills 目录全为 `as-<域>`；agent-presets 中 5 个 worker-*.cordis.yml 与 agent.cordis.yml 并列。
- 来源：`C:\Users\Administrator\.dsh\skills\as-ctf-pwn`（inventory.json: dirs_depth2）
- 来源：`C:\Users\Administrator\.dsh\.agent-presets\redteam\worker-recon.cordis.yml`（inventory.json: names_sample）

### MEM-HAB-NAME-005 备份保留原名并追加 .bak-<标签>-<时间戳>
- 结论：不改原文件名，追加标签与时间戳：agent.cordis.yml.bak-listagents-20261218-220131、.claude.json.backup.1797498406190。
- 证据：presets 5 个 bak、claude 5 个 backup、sessions 5 个 .bak-*、workbuddy memory 1 个 .bak。
- 来源：`C:\Users\Administrator\.dsh\.agent-presets\redteam\agent.cordis.yml.bak-listagents-20261218-220131`（observed）
- 来源：`C:\Users\Administrator\.claude\backups\.claude.json.backup.1797498406190`（observed）
- 来源：`C:\Users\Administrator\.dsh\sessions`（inventory.json: dsh_sessions.exts_top）

### MEM-HAB-NAME-006 中文文件名只用于面向人的成品报告
- 结论：中文名保留给最终交付物：感染清单.md、清理报告.md、隔离区对照表.md、问候语-完整导出.md、步阳江南壹号83B装修/。
- 证据：workspace_dsh 命名抽样 cjk=9，全部落在报告与交付目录。
- 来源：`C:\Users\Administrator\Desktop\DSH\清理报告.md`（observed）
- 来源：`C:\Users\Administrator\Desktop\DSH\out\步阳江南壹号83B装修`（inventory.json: workspace_dsh.dirs_depth2）
