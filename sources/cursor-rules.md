# cursor rules

### MEM-SRC-CU-001 规则文件必须 .mdc，靠三个 frontmatter 字段决定加载方式
- 结论：alwaysApply=true → 每次会话；false+globs → 上下文命中匹配文件时自动附加；false+description → Agent 按描述判断相关性；两字段都空 → 仅 @my-rule 手动引用。
- 证据：官方 Rules 文档的 frontmatter 行为表。
- 来源：https://cursor.com/docs/context/rules（Cursor/Grok Build 官方文档，抓取 2026-12-22，渲染自 docs.grok.com/build/agents-window/rules）

### MEM-SRC-CU-002 规则分四类：Project / User / Team / AGENTS.md
- 结论：Project 规则在 .cursor/rules 下受版本控制；User 规则全局；Team 规则由面板管理；AGENTS.md 是 .cursor/rules 的简单替代。
- 证据：官方 Rules 文档四种类型说明。
- 来源：https://cursor.com/docs/context/rules（抓取 2026-12-22）

### MEM-SRC-CU-003 纯 .md 放进 .cursor/rules 会被忽略
- 结论：规则必须带 frontmatter 的 .mdc；想要纯 Markdown 就用 AGENTS.md。规则内容注入模型上下文开头，可用子目录组织（frontend/ backend/）。
- 证据：官方 Rules 文档文件结构章节。
- 来源：https://cursor.com/docs/context/rules（抓取 2026-12-22）
