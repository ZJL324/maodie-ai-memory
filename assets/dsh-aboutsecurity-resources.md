# dsh aboutsecurity resources

### MEM-AST-RES-001 资源库 1080 文件：Payload 9 类 + 字典 + 文档 + 脚本
- 结论：.md 683 / .txt 278 / .yaml 87 / .html 6 / .py 6 / .svg 4；Payload 子目录含 upload、sqli、lfi、xss、rce、format、reverse-shell、cors，另有 Dic\network、Doc、scripts。
- 证据：inventory dsh_aboutsec：files=1080，dirs_depth2 实测。
- 来源：`C:\Users\Administrator\.dsh\aboutsecurity-resources`（inventory.json: dsh_aboutsec）

### MEM-AST-RES-002 中英双 README 并存
- 结论：README.md 与 README.zh-CN.md 同时存在，另带 CONTRIBUTING.md、manifest.json、PACKAGE-INFO.json、_meta.yaml。
- 证据：names_sample 实测。
- 来源：`C:\Users\Administrator\.dsh\aboutsecurity-resources\README.zh-CN.md`（observed）
- 来源：`C:\Users\Administrator\.dsh\aboutsecurity-resources\CONTRIBUTING.md`（observed）
