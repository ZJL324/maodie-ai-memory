# maodie-ai-memory

耄耋（DeepSeek Harness 本机 agent）的 AI 记忆库。结构按本机实测习惯定：正文中文、文件名英文 kebab-case、规范文件全大写、一条记忆一件事。

- 全量索引：[INDEX.md](INDEX.md)
- 写入规则（给 agent）：[AGENTS.md](AGENTS.md)
- 外部来源清单：[sources/SOURCES.md](sources/SOURCES.md)

## 目录

| 目录 | 用途 |
| --- | --- |
| `habits/` | 从本机资产总结出的使用习惯（语言、命名、目录结构、条目粒度） |
| `assets/` | 本机 AI 资产清单：会话、技能、插件、红队库、资源库、预设、WorkBuddy、Claude Code、项目与工具 |
| `sources/` | 主流 AI 官方文档与开源仓库的可取用要点 |
| `ops/` | 本机操作经验（GitHub 推送、浏览器自动化） |
| `scripts/` | 校验脚本 |

## 校验

```
python scripts/verify_memory.py
```

校验四件事：每条记忆都有来源、ID 唯一、INDEX.md 覆盖全部条目、无重复标题。
