# SOURCES.md

选用的外部来源（抓取日期 2026-12-22，均为本机可访问的官方文档或开源仓库）：

| # | 来源 | 类型 | 取用要点落在 |
| --- | --- | --- | --- |
| 1 | [Claude Code — How Claude remembers your project](https://code.claude.com/docs/en/memory) | 官方文档 | `sources/claude-code-memory.md` |
| 2 | [OpenAI Help Center — Memory in ChatGPT](https://help.openai.com/en/articles/8590148-memory-faq) | 官方文档 | `sources/chatgpt-memory.md` |
| 3 | [Cursor / Grok Build — Rules](https://cursor.com/docs/context/rules) | 官方文档（渲染自 docs.grok.com） | `sources/cursor-rules.md` |
| 4 | [GitHub Docs — Adding repository custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot) | 官方文档 | `sources/github-copilot-instructions.md` |
| 5 | [agentsmd/agents.md README](https://raw.githubusercontent.com/agentsmd/agents.md/main/README.md) | 开源仓库 | `sources/agents-md.md` |

## 选用理由

- 1 与 2 给出"记忆分作用域、分来源、可溯源、可纠正"的官方做法，直接决定本库的分域与来源标注。
- 3 与 4 给出"规则文件按路径与描述分层加载"的做法，直接决定本库的目录分层与 INDEX 索引。
- 5 是跨厂商的开放格式，决定本库把写入规则放在 `AGENTS.md` 而不是散落各文件。

## 未采用

- 各类第三方"AI 记忆模板"仓库：与本机实测习惯冲突（中文正文 + 英文 kebab 文件名 + 5–20KB 单主题），且无来源标注。
