# INDEX.md

全量索引，由 `scripts/verify_memory.py --reindex` 生成。共 61 条记忆。

| ID | 标题 | 文件 | 来源数 |
| --- | --- | --- | --- |
| `MEM-AST-CC-001` | Claude Code 本机配置 11 个文件，备份用 epoch 毫秒后缀 | [assets/claude-code.md](assets/claude-code.md) | 1 |
| `MEM-AST-CC-002` | Claude Code 目录含 projects / plugins / ide / sessions / backups | [assets/claude-code.md](assets/claude-code.md) | 1 |
| `MEM-AST-CON-001` | maodie-console 是运行中的 SQLite 库 | [assets/dsh-presets-and-console.md](assets/dsh-presets-and-console.md) | 1 |
| `MEM-AST-PRE-001` | agent 预设 14 个文件：1 个 agent + 5 个 worker + 备份 | [assets/dsh-presets-and-console.md](assets/dsh-presets-and-console.md) | 1 |
| `MEM-AST-PRJ-001` | DSH 工作区 871 个文件，脚本以 py/ps1 为主 | [assets/projects-and-tools.md](assets/projects-and-tools.md) | 1 |
| `MEM-AST-PRJ-002` | 桌面项目区 11592 个文件，含大量抓包与 Java 样本 | [assets/projects-and-tools.md](assets/projects-and-tools.md) | 1 |
| `MEM-AST-PRJ-003` | D:\DSH 是 Electron 运行时本体 | [assets/projects-and-tools.md](assets/projects-and-tools.md) | 1 |
| `MEM-AST-PRJ-004` | Ghidra 工程只有 tt_dll 一个 | [assets/projects-and-tools.md](assets/projects-and-tools.md) | 1 |
| `MEM-AST-PRJ-005` | 四份中文报告在 DSH 与桌面两处重复，视为同一批交付物 | [assets/projects-and-tools.md](assets/projects-and-tools.md) | 3 |
| `MEM-AST-RES-001` | 资源库 1080 文件：Payload 9 类 + 字典 + 文档 + 脚本 | [assets/dsh-aboutsecurity-resources.md](assets/dsh-aboutsecurity-resources.md) | 1 |
| `MEM-AST-RES-002` | 中英双 README 并存 | [assets/dsh-aboutsecurity-resources.md](assets/dsh-aboutsecurity-resources.md) | 2 |
| `MEM-AST-RT-001` | 红队库 = 23 个技能 md + knowledge.db + preset-declare.json + setup.sh | [assets/dsh-redteam.md](assets/dsh-redteam.md) | 1 |
| `MEM-AST-RT-002` | engagements 与 pocs 仍为空 | [assets/dsh-redteam.md](assets/dsh-redteam.md) | 1 |
| `MEM-AST-SES-001` | 历史会话 82 个文件，主体是 zstd 压缩 | [assets/dsh-sessions.md](assets/dsh-sessions.md) | 1 |
| `MEM-AST-SES-002` | 会话目录名是 cwd 转义 + session-<uuid> | [assets/dsh-sessions.md](assets/dsh-sessions.md) | 1 |
| `MEM-AST-SES-003` | 会话体积长尾明显 | [assets/dsh-sessions.md](assets/dsh-sessions.md) | 1 |
| `MEM-AST-SKL-001` | 技能目录 2058 个文件，以 Markdown 为主 | [assets/dsh-skills-and-plugins.md](assets/dsh-skills-and-plugins.md) | 1 |
| `MEM-AST-SKL-002` | 插件目录 2257 个文件，多出 mjs 构建脚本 | [assets/dsh-skills-and-plugins.md](assets/dsh-skills-and-plugins.md) | 1 |
| `MEM-AST-SKL-003` | skills 与 plugins 的 md/py/slide 计数高度重合，视为同一批资产的两处镜像 | [assets/dsh-skills-and-plugins.md](assets/dsh-skills-and-plugins.md) | 1 |
| `MEM-AST-SKL-004` | maodie-armor 是本机唯一成体系的插件 | [assets/dsh-skills-and-plugins.md](assets/dsh-skills-and-plugins.md) | 2 |
| `MEM-AST-WB-001` | WorkBuddy 项目记录 545 个文件，按 uuid 三件套命名 | [assets/workbuddy.md](assets/workbuddy.md) | 1 |
| `MEM-AST-WB-002` | WorkBuddy 已有 1 条记忆文件 | [assets/workbuddy.md](assets/workbuddy.md) | 1 |
| `MEM-AST-WB-003` | WorkBuddy 只装了 loomy 一个技能 | [assets/workbuddy.md](assets/workbuddy.md) | 1 |
| `MEM-HAB-DIR-001` | 技能包 = SKILL.md + references/ + scripts/ + examples/ | [habits/directory-layout.md](habits/directory-layout.md) | 2 |
| `MEM-HAB-DIR-002` | 插件包 = 代码分层 + 文档 + 许可 + 发布说明 | [habits/directory-layout.md](habits/directory-layout.md) | 2 |
| `MEM-HAB-DIR-003` | 文档跟着代码走，不另起仓库 | [habits/directory-layout.md](habits/directory-layout.md) | 1 |
| `MEM-HAB-DIR-004` | 落盘只写当前工作区 | [habits/directory-layout.md](habits/directory-layout.md) | 1 |
| `MEM-HAB-DIR-005` | 空目录是预留位，不是垃圾 | [habits/directory-layout.md](habits/directory-layout.md) | 2 |
| `MEM-HAB-GRAN-001` | 一条记忆只讲一件事，落在 5–20KB | [habits/entry-granularity.md](habits/entry-granularity.md) | 2 |
| `MEM-HAB-GRAN-002` | 标题层级封顶 3 级 | [habits/entry-granularity.md](habits/entry-granularity.md) | 2 |
| `MEM-HAB-GRAN-003` | 同族条目用固定小节模板 | [habits/entry-granularity.md](habits/entry-granularity.md) | 2 |
| `MEM-HAB-GRAN-004` | 大文件是例外且必须写明用途 | [habits/entry-granularity.md](habits/entry-granularity.md) | 2 |
| `MEM-HAB-LANG-001` | 内部思考一律简体中文，输出语言跟随用户 | [habits/language.md](habits/language.md) | 1 |
| `MEM-HAB-LANG-002` | 正文中文、文件名英文 | [habits/language.md](habits/language.md) | 3 |
| `MEM-HAB-LANG-003` | 文档标题语言跟随受众，层级不超过 3 级 | [habits/language.md](habits/language.md) | 2 |
| `MEM-HAB-LANG-004` | 交付说明统一中文 Markdown | [habits/language.md](habits/language.md) | 2 |
| `MEM-HAB-NAME-001` | 目录与文件用英文 kebab-case | [habits/naming.md](habits/naming.md) | 2 |
| `MEM-HAB-NAME-002` | 规范类文件名全大写 | [habits/naming.md](habits/naming.md) | 3 |
| `MEM-HAB-NAME-003` | 内部件与草稿件用下划线或点前缀 | [habits/naming.md](habits/naming.md) | 2 |
| `MEM-HAB-NAME-004` | 用域前缀和角色编号分层 | [habits/naming.md](habits/naming.md) | 2 |
| `MEM-HAB-NAME-005` | 备份保留原名并追加 .bak-<标签>-<时间戳> | [habits/naming.md](habits/naming.md) | 3 |
| `MEM-HAB-NAME-006` | 中文文件名只用于面向人的成品报告 | [habits/naming.md](habits/naming.md) | 2 |
| `MEM-OPS-BR-001` | 导航用 set_value <tab>:address，提交用桌面物理点击 | [ops/browser-automation.md](ops/browser-automation.md) | 1 |
| `MEM-OPS-BR-002` | 大写字母用 keypress 单独发，不要塞进 type_text | [ops/browser-automation.md](ops/browser-automation.md) | 1 |
| `MEM-OPS-GH-001` | GitHub App 用户令牌能推已有仓库，但不能建仓 | [ops/github-push.md](ops/github-push.md) | 2 |
| `MEM-OPS-GH-002` | HTTPS 推送用 x-access-token 作用户名 | [ops/github-push.md](ops/github-push.md) | 1 |
| `MEM-OPS-GH-003` | 设备授权页的按钮要点中再回车才提交 | [ops/github-push.md](ops/github-push.md) | 1 |
| `MEM-SRC-AG-001` | AGENTS.md 是给 agent 看的 README | [sources/agents-md.md](sources/agents-md.md) | 1 |
| `MEM-SRC-AG-002` | 推荐章节：环境提示 / 测试指令 / PR 指令，条目写成可执行命令 | [sources/agents-md.md](sources/agents-md.md) | 1 |
| `MEM-SRC-CC-001` | CLAUDE.md 四级作用域，越靠近 cwd 越后读 | [sources/claude-code-memory.md](sources/claude-code-memory.md) | 1 |
| `MEM-SRC-CC-002` | @path 导入语法与限制 | [sources/claude-code-memory.md](sources/claude-code-memory.md) | 1 |
| `MEM-SRC-CC-003` | .claude/rules/ 一文件一主题 + paths 作用域 | [sources/claude-code-memory.md](sources/claude-code-memory.md) | 1 |
| `MEM-SRC-CC-004` | 指令要具体可验证，单文件控制在 200 行内 | [sources/claude-code-memory.md](sources/claude-code-memory.md) | 1 |
| `MEM-SRC-CG-001` | ChatGPT 记忆有五类来源 | [sources/chatgpt-memory.md](sources/chatgpt-memory.md) | 1 |
| `MEM-SRC-CG-002` | 回答下方 Sources 溯源 + 就地纠正 | [sources/chatgpt-memory.md](sources/chatgpt-memory.md) | 1 |
| `MEM-SRC-CG-003` | 删除语义要分清 | [sources/chatgpt-memory.md](sources/chatgpt-memory.md) | 1 |
| `MEM-SRC-CU-001` | 规则文件必须 .mdc，靠三个 frontmatter 字段决定加载方式 | [sources/cursor-rules.md](sources/cursor-rules.md) | 1 |
| `MEM-SRC-CU-002` | 规则分四类：Project / User / Team / AGENTS.md | [sources/cursor-rules.md](sources/cursor-rules.md) | 1 |
| `MEM-SRC-CU-003` | 纯 .md 放进 .cursor/rules 会被忽略 | [sources/cursor-rules.md](sources/cursor-rules.md) | 1 |
| `MEM-SRC-GH-001` | 三类仓库自定义指令文件 | [sources/github-copilot-instructions.md](sources/github-copilot-instructions.md) | 1 |
| `MEM-SRC-GH-002` | AGENTS.md 取目录树中最近的一份 | [sources/github-copilot-instructions.md](sources/github-copilot-instructions.md) | 1 |

## 按文件

- [assets/claude-code.md](assets/claude-code.md)：`MEM-AST-CC-001`、`MEM-AST-CC-002`
- [assets/dsh-aboutsecurity-resources.md](assets/dsh-aboutsecurity-resources.md)：`MEM-AST-RES-001`、`MEM-AST-RES-002`
- [assets/dsh-presets-and-console.md](assets/dsh-presets-and-console.md)：`MEM-AST-CON-001`、`MEM-AST-PRE-001`
- [assets/dsh-redteam.md](assets/dsh-redteam.md)：`MEM-AST-RT-001`、`MEM-AST-RT-002`
- [assets/dsh-sessions.md](assets/dsh-sessions.md)：`MEM-AST-SES-001`、`MEM-AST-SES-002`、`MEM-AST-SES-003`
- [assets/dsh-skills-and-plugins.md](assets/dsh-skills-and-plugins.md)：`MEM-AST-SKL-001`、`MEM-AST-SKL-002`、`MEM-AST-SKL-003`、`MEM-AST-SKL-004`
- [assets/projects-and-tools.md](assets/projects-and-tools.md)：`MEM-AST-PRJ-001`、`MEM-AST-PRJ-002`、`MEM-AST-PRJ-003`、`MEM-AST-PRJ-004`、`MEM-AST-PRJ-005`
- [assets/workbuddy.md](assets/workbuddy.md)：`MEM-AST-WB-001`、`MEM-AST-WB-002`、`MEM-AST-WB-003`
- [habits/directory-layout.md](habits/directory-layout.md)：`MEM-HAB-DIR-001`、`MEM-HAB-DIR-002`、`MEM-HAB-DIR-003`、`MEM-HAB-DIR-004`、`MEM-HAB-DIR-005`
- [habits/entry-granularity.md](habits/entry-granularity.md)：`MEM-HAB-GRAN-001`、`MEM-HAB-GRAN-002`、`MEM-HAB-GRAN-003`、`MEM-HAB-GRAN-004`
- [habits/language.md](habits/language.md)：`MEM-HAB-LANG-001`、`MEM-HAB-LANG-002`、`MEM-HAB-LANG-003`、`MEM-HAB-LANG-004`
- [habits/naming.md](habits/naming.md)：`MEM-HAB-NAME-001`、`MEM-HAB-NAME-002`、`MEM-HAB-NAME-003`、`MEM-HAB-NAME-004`、`MEM-HAB-NAME-005`、`MEM-HAB-NAME-006`
- [ops/browser-automation.md](ops/browser-automation.md)：`MEM-OPS-BR-001`、`MEM-OPS-BR-002`
- [ops/github-push.md](ops/github-push.md)：`MEM-OPS-GH-001`、`MEM-OPS-GH-002`、`MEM-OPS-GH-003`
- [sources/agents-md.md](sources/agents-md.md)：`MEM-SRC-AG-001`、`MEM-SRC-AG-002`
- [sources/chatgpt-memory.md](sources/chatgpt-memory.md)：`MEM-SRC-CG-001`、`MEM-SRC-CG-002`、`MEM-SRC-CG-003`
- [sources/claude-code-memory.md](sources/claude-code-memory.md)：`MEM-SRC-CC-001`、`MEM-SRC-CC-002`、`MEM-SRC-CC-003`、`MEM-SRC-CC-004`
- [sources/cursor-rules.md](sources/cursor-rules.md)：`MEM-SRC-CU-001`、`MEM-SRC-CU-002`、`MEM-SRC-CU-003`
- [sources/github-copilot-instructions.md](sources/github-copilot-instructions.md)：`MEM-SRC-GH-001`、`MEM-SRC-GH-002`
