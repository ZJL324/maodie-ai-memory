# github push

### MEM-OPS-GH-001 GitHub App 用户令牌能推已有仓库，但不能建仓
- 结论：device flow 拿到的 ghu_ 令牌对账号仓库有 push/admin（GET /user/repos 返回 permissions.push=true），但 POST /user/repos 建仓返回 403；建仓改走网页 https://github.com/new。
- 证据：本次实测：令牌写入 tmp/gh_token2.txt 后 GET /repos/ZJL324/maodie-ai-memory → push=True。
- 来源：`C:\Users\Administrator\Desktop\DSH\tmp\gh_token2.txt`（observed）
- 来源：https://api.github.com/user/repos（实测返回）

### MEM-OPS-GH-002 HTTPS 推送用 x-access-token 作用户名
- 结论：remote 写成 https://x-access-token:<token>@github.com/<owner>/<repo>.git 即可免交互推送；令牌不要写进仓库文件。
- 证据：本次推送成功路径。
- 来源：https://docs.github.com/en/get-started/getting-started-with-git/caching-your-github-credentials-in-git（GitHub Docs）

### MEM-OPS-GH-003 设备授权页的按钮要点中再回车才提交
- 结论：GitHub /login/device/confirmation 的"授权"按钮在部分窗口状态下点击只聚焦不提交，focus 后发 Enter 才跳到 success。
- 证据：本次实测：点击后页面未跳转，Enter 后进入 /login/device/success。
- 来源：https://github.com/login/device/success（observed）
