# chatgpt memory

### MEM-SRC-CG-001 ChatGPT 记忆有五类来源
- 结论：过往聊天、已存记忆（saved memories）、自定义指令、Library/Space 文件、连接的应用（如 Gmail）；入口 Settings → Personalization → Memory。
- 证据：官方帮助中心 Memory FAQ。
- 来源：https://help.openai.com/en/articles/8590148-memory-faq（OpenAI Help Center，抓取 2026-12-22）

### MEM-SRC-CG-002 回答下方 Sources 溯源 + 就地纠正
- 结论：每条回答显示来源（过去聊天 / 已存记忆 / 自定义指令 / 文件 / 邮件），可标记 Relevant、Not relevant、Why this memory?、Make a correction。
- 证据：官方帮助中心 Sources 章节。
- 来源：https://help.openai.com/en/articles/8590148-memory-faq（抓取 2026-12-22）

### MEM-SRC-CG-003 删除语义要分清
- 结论："Don't mention this again" 只减少引用不删来源；"Delete and turn off memory" 不删聊天记录；彻底移除需同时删 saved memory、原聊天与其它来源；删除的 saved memory 日志最多保留 30 天。
- 证据：官方帮助中心删除章节。
- 来源：https://help.openai.com/en/articles/8590148-memory-faq（抓取 2026-12-22）
