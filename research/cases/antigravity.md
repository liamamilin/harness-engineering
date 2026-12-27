# Google Antigravity：以任务环境、可见交付与远端运行扩展 Harness

2026-12-28 访问官方文档（D）。没有取得产品完整内部运行时的固定源码；不把 Gemini CLI 的开源代码称作 Antigravity 内部实现。文档覆盖多种 App/CLI/IDE/远端账号及版本，默认配置限定于页面所述范围，非所有用户一致。

- **AG-D01** [Projects](https://antigravity.google/docs/projects/)：Project 可包含多个工作目录/仓库，并拥有项目级权限与设置。Local 与 New Worktree 分离活动工作区和任务工作区。工作树隔离 Git 文件，但不自动隔离数据库、外部服务、密钥或非 Git 目录。
- **AG-D02** [Get started](https://antigravity.google/docs/getting-started/) 与 [Google Codelab](https://codelabs.developers.google.com/getting-started-google-antigravity)：公开展示计划、任务清单、变更、页面截图与验证总结等产物及计划审核。它们把某些中间判断外化，供用户审查；其存在不证明底层验证覆盖完整，更不证明产物真实性。
- **AG-D03** [Browser use](https://antigravity.google/docs/browser/?tab=ide)：公开描述浏览器交互、视觉和控制台/网络观察能力。对应 P04/P05/P10，把执行后的真实 UI 状态反馈给 Agent。不同产品入口的浏览器机制与可用性不同。
- **AG-D04** [Permissions](https://antigravity.google/docs/permissions/)：文档以 action(target) 表示授权资源，区分文件读取/写入、命令、URL 与 MCP，规则也能影响沙箱；有显式审批和自动模式。未实测授权匹配、操作系统隔离或网络代理安全性。不能把“允许工具”与“允许工具可执行的所有行为”混为一谈。
- **AG-D05** [Remote Agents](https://antigravity.google/docs/remote-agents/)：文档称远程会话使用独立云环境，支持安装命令、启动后台服务与项目资源，能在客户端离线时执行；凭据可通过按允许域名注入的网络代理提供，不必把原始密钥暴露给运行环境。公开功能与具体账号/地区限制须以当前页面为准。
- **AG-D06** [Feature overview](https://antigravity.google/docs/features/)：公开描述远端运行、源代码控制、自动任务与并行协作，以及远程控制本机的不同方式。它们具有不同的执行位置、状态与风险边界。

## 设计推论而非源码结论

1. 执行世界是一级对象：模型的对话可以在不同 workspace、甚至不同计算机中运行。任务环境需记录资源范围、初始代码、依赖、身份与可复建步骤。
2. 计划、运行证据和交付物需要可独立审查；不应把长篇模型思维作为交付证据。
3. Git 工作树构成隔离机制的一种；身份凭据、网络、外部写操作仍需独立治理。
4. 客户端控制与远端 Agent 执行可分离；任务须有独立于 UI 的生命周期。

对应 P04/P05/P08/P09/P10/P11/P12/P13。[交付与验证方案](../../design-space/delivery-and-verification.md)。
