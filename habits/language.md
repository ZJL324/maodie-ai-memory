# language

### MEM-HAB-LANG-001 内部思考一律简体中文，输出语言跟随用户
- 结论：思考链（reasoning/计划/自检）用简体中文；代码标识符、路径、命令、报错原文保持原样。
- 证据：全局规则原文："内部思考（reasoning / thinking / 计划 / 自检）一律用简体中文写"。
- 来源：`C:\Users\Administrator\.dsh\AGENTS.md` §0（observed）

### MEM-HAB-LANG-002 正文中文、文件名英文
- 结论：面向人的正文与报告用中文；文件名、目录名、脚本名一律英文（kebab-case），标识符不翻译。
- 证据：skills 抽样 364 个文件名 cjk=0、numbered=0；redteam 23 个技能全英文 kebab-case；中文名只出现在报告类（感染清单.md 等）。
- 来源：`C:\Users\Administrator\.dsh\skills`（inventory.json: dsh_skills.naming）
- 来源：`C:\Users\Administrator\.dsh\redteam\skills`（inventory.json: dsh_redteam.names_sample）
- 来源：`C:\Users\Administrator\Desktop\DSH\感染清单.md`（observed）

### MEM-HAB-LANG-003 文档标题语言跟随受众，层级不超过 3 级
- 结论：同一批 .md 中标题既有中文也有英文（如 `# AboutSecurity` 与 `# 成人虚构写作`），但 H1-H3 之外不再下钻。
- 证据：inventory dsh_skills.md_headings 抽样 21 个文件，标题全部 ≤ 3 级（# / ## / ###）。
- 来源：`C:\Users\Administrator\.dsh\skills\aboutsecurity\SKILL.md`（inventory.json: md_headings）
- 来源：`C:\Users\Administrator\.dsh\skills\adult-fiction\SKILL.md`（inventory.json: md_headings）

### MEM-HAB-LANG-004 交付说明统一中文 Markdown
- 结论：对外交付（清单、报告、结论）用中文 Markdown，先给结论再给证据。
- 证据：本机 redteam 技能与 maodie-armor docs 全部为中文 Markdown 交付物。
- 来源：`C:\Users\Administrator\.dsh\redteam\skills\active-scan.md`（observed）
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\docs\STATUS.md`（observed）
