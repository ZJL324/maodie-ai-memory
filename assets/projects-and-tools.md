# projects and tools

### MEM-AST-PRJ-001 DSH 工作区 871 个文件，脚本以 py/ps1 为主
- 结论：.py 179 / .txt 152 / .ps1 108 / .da 98 / 无扩展 85 / .exe 32；目录含 tt、tmp、closeguard、mx6host、canary2、.memsearch\memory。
- 证据：inventory workspace_dsh：files=871。
- 来源：`C:\Users\Administrator\Desktop\DSH`（inventory.json: workspace_dsh）

### MEM-AST-PRJ-002 桌面项目区 11592 个文件，含大量抓包与 Java 样本
- 结论：.md 1902 / .py 1281 / .txt 862 / .out 842 / .java 808 / .pcap 785；目录含 dsh部署软件、WorkBuddy部署、火绒工具合集、5.1聊天、440\570。
- 证据：inventory desktop_projects：files=11592。
- 来源：`C:\Users\Administrator\Desktop`（inventory.json: desktop_projects）

### MEM-AST-PRJ-003 D:\DSH 是 Electron 运行时本体
- 结论：2442 文件：.py 691 / 无扩展 638 / .tcl 252 / .h 214 / .msg 145 / .enc 80；含 DeepSeek Harness.exe、resources\app、resources\runtime。
- 证据：inventory d_dsh：files=2442。
- 来源：`D:\DSH\DeepSeek Harness.exe`（inventory.json: d_dsh）

### MEM-AST-PRJ-004 Ghidra 工程只有 tt_dll 一个
- 结论：D:\ghidra_proj 下 tt_dll.gpr + project.prp + tt_dll.rep（idata / versioned / user）。
- 证据：inventory d_ghidra：files=10。
- 来源：`D:\ghidra_proj\tt_dll.gpr`（inventory.json: d_ghidra）

### MEM-AST-PRJ-005 四份中文报告在 DSH 与桌面两处重复，视为同一批交付物
- 结论：感染清单.md、清理报告.md、隔离区对照表.md、问候语-完整导出.md 同时出现在 Desktop\DSH 与 Desktop\ 扫描结果中，统计时只算一次。
- 证据：两次扫描 md_headings 命中同名文件；DSH 为原始位置。
- 来源：`C:\Users\Administrator\Desktop\DSH\感染清单.md`（observed）
- 来源：`C:\Users\Administrator\Desktop\DSH\清理报告.md`（observed）
- 来源：`C:\Users\Administrator\Desktop\DSH\隔离区对照表.md`（observed）
