# Gemini CLI / Antigravity：首轮公开资料

证据 D；2026-12-28 访问，尚未固定源码版本。

- G01：[Core](https://geminicli.com/docs/core/)：CLI 将核心模型通信、工具协调、状态管理和安全逻辑集中于 core 包。对应 P02/P03/P05/P07/P08。
- G02：[Tools](https://geminicli.com/docs/reference/tools/)：工具层具有读取、写入、执行及扩展能力；策略/审批和隔离属于不同控制环节。对应 P05/P08。
- G03：[Configuration](https://geminicli.com/docs/reference/configuration/)：记录了压缩阈值、历史长度、输出限制、沙箱等可配置机制。具体默认值需按版本验证。对应 P03/P08/P13。
- G04：[ACP](https://geminicli.com/docs/cli/acp-mode/)：公开协议支持客户端连接、会话和工具批准交互。对应 P12。
- G05：[官网](https://geminicli.com/) 当前显示 Gemini CLI 正迁移至 Antigravity；不能将旧 CLI 源码直接归为继任产品内部实现。

下一步：核实官方源码及最后维护版本；追踪 core loop、工具 registry、policy、context 的源码；Antigravity 单开闭源案例。

**后续进度：** 已固定 Gemini CLI 源码并跟踪交互 CLI 路径，证据 G-S01–G-S05 见[源码实证 01](source-audit-01.md)。Antigravity 不在本次源码证据范围内。

## 后续专项取证
- [Gemini CLI 固定版本源码实证](source-audit-01.md)。
- [Antigravity 独立产品边界](antigravity.md)：公开行为与内部未知，不将 Gemini CLI 源码直接归属于 Antigravity。
- [第三批源码实证](source-audit-03.md) G-S06–G-S09、G-D01/02（执行、沙箱扩权、记录与 headless 事件）。
- [第四批源码实证](source-audit-04.md) G-S10–12、G-D03：路由、模型 availability 与分类重试。
