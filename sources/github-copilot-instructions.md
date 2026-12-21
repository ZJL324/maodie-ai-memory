# github copilot instructions

### MEM-SRC-GH-001 三类仓库自定义指令文件
- 结论：全仓 `.github/copilot-instructions.md`；路径特定 `.github/instructions/NAME.instructions.md`（与全仓指令同时生效）；Agent 指令 `AGENTS.md`（可多份）。
- 证据：GitHub Docs 官方页面。
- 来源：https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot（GitHub Docs，抓取 2026-12-22）

### MEM-SRC-GH-002 AGENTS.md 取目录树中最近的一份
- 结论：多份 AGENTS.md 共存时，离当前工作文件最近的那份优先；也可用根目录单个 CLAUDE.md 或 GEMINI.md 代替。
- 证据：GitHub Docs 官方页面 Agent instructions 章节。
- 来源：https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot（抓取 2026-12-22）
