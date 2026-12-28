# GitHub Pages 阅读站

本目录包含纯静态阅读器，入口为仓库根目录 index.html；.nojekyll 保留原始 Markdown 和静态资源。页面读取同一部署版本的 Markdown，不复制研究正文。目录种子 catalog.json 由本轮可达的 44 篇文档初始化；浏览与全文搜索会发现已链接的新文档（每轮搜索最多扫描 250 篇）。孤立文档需加入某个已链接的索引或 README。主页研究状态为简短人工维护文案，最新进度以 PROGRESS.md 为准。

## 启用发布（仓库管理员）

1. 打开 https://github.com/liamamilin/harness-engineering/settings/pages
2. Build and deployment → Source → Deploy from a branch
3. Branch 选择 main，目录选择 /(root)，点击 Save。
4. 等待 GitHub Pages 构建完成，再访问 https://liamamilin.github.io/harness-engineering/ 。

仓库已存在网站源码；发布设置尚未通过管理员登录启用/确认。无需额外编译服务或部署 workflow。本地预览：在仓库根目录执行 `python3 -m http.server 8000`，浏览 http://localhost:8000/ 。不要以 file:// 方式打开，因为文档加载需 HTTP。

## 依赖与限制

- 使用 vendored Marked 17.0.5（MIT；许可证见 vendor/marked-license.txt），无 CDN 请求；构建白名单 DOM，外部文件链接指向 GitHub。
- Markdown 支持表格、代码块、章节、列表；Mermaid 目前保留源码显示，未渲染动态图。
- 44/44 文档存在且通过 Markdown 解析；JS 语法检查通过。当前环境 Chromium 可执行文件缺失，尚未完成浏览器端桌面、手机和搜索交互的端到端验收，发布后需复核。
