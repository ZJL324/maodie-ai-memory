# directory layout

### MEM-HAB-DIR-001 技能包 = SKILL.md + references/ + scripts/ + examples/
- 结论：一个技能一个目录，入口 SKILL.md，长内容拆进 references/，可执行物放 scripts/，样例放 examples.md。
- 证据：skills 二级目录实测：as-ctf-pwn\references(20)、fin-ops-fraud-laundering\scripts(14)、library\page(28)、wecom-unified\references(133)。
- 来源：`C:\Users\Administrator\.dsh\skills`（inventory.json: dsh_skills.dirs_depth2）
- 来源：`C:\Users\Administrator\.dsh\skills\adult-fiction\examples.md`（observed）

### MEM-HAB-DIR-002 插件包 = 代码分层 + 文档 + 许可 + 发布说明
- 结论：maodie-armor 结构：scripts/ lib/ prompts/ docs/ tests/ console/ gateway/ config/ examples/ skills/，根放 README.md、AGENTS.md、LICENSE、RELEASE-*.md、THIRD-PARTY-NOTICES.md。
- 证据：plugins dirs_depth2 与 names_sample 实测，docs 下有 STATUS.md / EXT-POINTS.md / UNLOCK.md / WATERFALL.md。
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor`（inventory.json: dsh_plugins）
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\docs\STATUS.md`（observed）

### MEM-HAB-DIR-003 文档跟着代码走，不另起仓库
- 结论：规则写在项目内 AGENTS.md：现场做出来的东西当场收进项目、文档跟着代码走、阶段表跟目标形态走不套模板。
- 证据：maodie-armor/AGENTS.md 三条标题原文。
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\AGENTS.md`（observed）

### MEM-HAB-DIR-004 落盘只写当前工作区
- 结论：写与删只落在 cwd（含 ./tmp、./out、./.scratch、./.dsh-out），不写主目录、桌面、临时目录、宿主状态目录。
- 证据：全局规则 §8 落盘边界原文。
- 来源：`C:\Users\Administrator\.dsh\AGENTS.md` §8（observed）

### MEM-HAB-DIR-005 空目录是预留位，不是垃圾
- 结论：engagements/、pocs/、reports/、vendor/ 保持 0 文件，代表结构占位，删目录等于丢语义。
- 证据：redteam dirs_depth2 中 engagements=0、pocs=0；maodie-armor reports=0、vendor=0。
- 来源：`C:\Users\Administrator\.dsh\redteam\engagements`（inventory.json: dsh_redteam.dirs_depth2）
- 来源：`C:\Users\Administrator\.dsh\plugins\maodie-armor\reports`（inventory.json: dsh_plugins.dirs_depth2）
