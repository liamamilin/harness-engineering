# OpenCode：首轮公开资料

证据 D；2026-12-28 访问。

- O01：[Compaction](https://opencode.ai/docs/compaction/)：文档描述将历史摘要与近期原始消息一并保留，支持后续压缩增量更新，涉及缓存利用和细节保留两种目标。对应 P03/P07。
- O02：[Permissions](https://opencode.ai/docs/permissions/)：文档描述针对动作和资源的策略，以及 agent 层配置和批准持久化。默认规则不是安全建议，必须按版本实际核验。对应 P08。
- O03：[Agents](https://opencode.ai/docs/agents/)：不同 Agent 配置和委派机制提供任务角色划分；需源码查清子任务生命周期、可见状态和权限继承。对应 P06/P09。
- 源码入口：[anomalyco/opencode](https://github.com/anomalyco/opencode)。

下一步：固定 commit，追踪 prompt/session/processor、模型适配、工具注册、compaction、permission、插件事件与任务恢复；上述是建议检索目标而非已经验证的路径。

**后续进度：** 已固定源码版本，当前路径为 packages/core/src/session/runner 等，证据 O-S01–O-S05 见[源码实证 01](source-audit-01.md)。

第三批：见 [权限与存储](source-audit-03.md) O-S06–O-S10、O-D01；实际 OS 强制、外部 HTTP 桥仍是缺口。
- [第四批源码实证](source-audit-04.md) O-S11–14、O-D02：适配、timeout、请求与费用来源。
