# -*- coding: utf-8 -*-
"""校验记忆库：来源必填、ID 唯一、索引覆盖、无重复标题。--reindex 重建 INDEX.md。"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"INDEX.md", "README.md", "AGENTS.md", "SOURCES.md"}
ID_RE = re.compile(r"^###\s+(MEM-[A-Z]+-[A-Z0-9]+-\d{3})\s+(.+)$")
SRC_RE = re.compile(r"^-\s*来源：(.+)$")

def collect():
    items = []
    for base, _dirs, files in os.walk(ROOT):
        for f in files:
            if not f.endswith(".md") or f in SKIP:
                continue
            rel = os.path.relpath(os.path.join(base, f), ROOT).replace("\\", "/")
            text = io.open(os.path.join(base, f), encoding="utf-8").read()
            cur = None
            for line in text.splitlines():
                m = ID_RE.match(line)
                if m:
                    if cur:
                        items.append(cur)
                    cur = {"id": m.group(1), "title": m.group(2).strip(), "file": rel, "sources": []}
                    continue
                if cur:
                    s = SRC_RE.match(line)
                    if s:
                        cur["sources"].append(s.group(1).strip())
            if cur:
                items.append(cur)
    return items

def build_index(items):
    lines = ["# INDEX.md", "",
             "全量索引，由 `scripts/verify_memory.py --reindex` 生成。共 %d 条记忆。" % len(items), "",
             "| ID | 标题 | 文件 | 来源数 |", "| --- | --- | --- | --- |"]
    for it in sorted(items, key=lambda x: x["id"]):
        lines.append("| `%s` | %s | [%s](%s) | %d |" % (it["id"], it["title"], it["file"], it["file"], len(it["sources"])))
    lines += ["", "## 按文件", ""]
    byfile = {}
    for it in items:
        byfile.setdefault(it["file"], []).append(it)
    for f in sorted(byfile):
        lines.append("- [%s](%s)：%s" % (f, f, "、".join("`%s`" % x["id"] for x in sorted(byfile[f], key=lambda y: y["id"]))))
    io.open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

def main():
    items = collect()
    errs = []
    ids = {}
    titles = {}
    for it in items:
        if it["id"] in ids:
            errs.append("重复 ID: %s (%s, %s)" % (it["id"], ids[it["id"]], it["file"]))
        ids[it["id"]] = it["file"]
        t = it["title"]
        if t in titles:
            errs.append("重复标题: %s (%s, %s)" % (t, titles[t], it["file"]))
        titles[t] = it["file"]
        if not it["sources"]:
            errs.append("缺来源: %s (%s)" % (it["id"], it["file"]))
        for s in it["sources"]:
            if "`" not in s and "http" not in s:
                errs.append("来源格式异常: %s -> %s" % (it["id"], s))
    if "--reindex" in sys.argv:
        build_index(items)
        print("INDEX.md 已重建：%d 条" % len(items))
    idx_path = os.path.join(ROOT, "INDEX.md")
    idx = io.open(idx_path, encoding="utf-8").read() if os.path.exists(idx_path) else ""
    for it in items:
        if it["id"] not in idx:
            errs.append("索引缺失: %s" % it["id"])
    if errs:
        print("FAIL (%d)" % len(errs))
        for e in errs:
            print(" - " + e)
        sys.exit(1)
    print("OK：%d 条记忆，来源齐全，ID 唯一，索引覆盖" % len(items))

if __name__ == "__main__":
    main()
