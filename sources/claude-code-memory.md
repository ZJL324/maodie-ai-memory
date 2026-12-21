# claude code memory

### MEM-SRC-CC-001 CLAUDE.md 四级作用域，越靠近 cwd 越后读
- 结论：Managed policy（/Library/Application Support/ClaudeCode/CLAUDE.md 或 C:\Program Files\ClaudeCode\CLAUDE.md）→ User（~/.claude/CLAUDE.md）→ Project（./CLAUDE.md 或 ./.claude/CLAUDE.md）→ Local（./CLAUDE.local.md，需 gitignore）；全部拼接不覆盖，cwd 祖先目录启动即加载，子目录用到才加载。
- 证据：官方文档 memory 页原文。
- 来源：https://code.claude.com/docs/en/memory（Claude Code 官方文档，抓取 2026-12-22）

### MEM-SRC-CC-002 @path 导入语法与限制
- 结论：在 CLAUDE.md 里写 `@path/to/file` 即可导入；相对路径相对包含它的文件；Windows 必须用正斜杠；含空格用 `\ ` 转义；代码块与反引号内不导入；最多 4 跳。
- 证据：官方文档导入章节。
- 来源：https://code.claude.com/docs/en/memory（抓取 2026-12-22）

### MEM-SRC-CC-003 .claude/rules/ 一文件一主题 + paths 作用域
- 结论：规则文件用描述性文件名（testing.md、api-design.md），可用 YAML frontmatter `paths:` 限定生效路径。
- 证据：官方文档 rules 章节。
- 来源：https://code.claude.com/docs/en/memory（抓取 2026-12-22）

### MEM-SRC-CC-004 指令要具体可验证，单文件控制在 200 行内
- 结论：写 "Use 2-space indentation" 而不是 "Format code properly"；矛盾指令会被任意挑选，用 `/doctor prompt-audit` 审计；auto memory 存 MEMORY.md，每会话只加载前 200 行或 25KB。
- 证据：官方文档最佳实践与 auto memory 章节。
- 来源：https://code.claude.com/docs/en/memory（抓取 2026-12-22）
