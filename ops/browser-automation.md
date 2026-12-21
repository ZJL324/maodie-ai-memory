# browser automation

### MEM-OPS-BR-001 导航用 set_value <tab>:address，提交用桌面物理点击
- 结论：浏览器通道 set_value("tf…:address", url) 能可靠导航并等待页面；表单提交与按钮点击用桌面通道物理坐标 + Enter。
- 证据：本次实测：导航到 /new 与 device 授权页均成功。
- 来源：`C:\Users\Administrator\Desktop\DSH\tmp`（本次会话操作记录）

### MEM-OPS-BR-002 大写字母用 keypress 单独发，不要塞进 type_text
- 结论：type_text 逐字符输入中文与符号稳定，但连续大写字母/快捷键会被吞；大写与组合键用 keypress 单独发送。
- 证据：本次实测：设备码输入时逐字符有效，keypress 大写失败。
- 来源：`C:\Users\Administrator\Desktop\DSH\tmp`（本次会话操作记录）
