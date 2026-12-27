# Claude Code / Agent SDK：首轮公开资料

证据 D；2026-12-28 访问。产品文档不等于完整内部实现。

- A01：[How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)：描述项目和终端工具、持久会话及本地日志、分支会话和上下文压缩。对应 P03/P04/P05/P07。
- A02：[Hooks](https://code.claude.com/docs/en/hooks)：在工具前后、任务结束等生命周期事件配置回调，用于在关键节点将验证或策略注入运行过程。对应 P06/P08/P10。
- A03：[Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)（2025-11-26）：公开实验提出初次会话准备环境、后续会话逐步工作并留下进度及版本记录。其观察表明，仅靠上下文压缩未必能避免半完成工作和错误结束判断。对应 P07/P10/P11/P13。
- 未验证：内部上下文选择算法、模型服务调度、商业客户端所有运行逻辑、公开实验对其他任务的普适性。

下一步：把公开 API、SDK 与客户端分开核对；构造跨窗口恢复与 hook 验证的受控实验设计。

## 后续专项取证
见 [Claude SDK 与长任务](claude-sdk-and-long-running.md)：固定 SDK 客户端源码、公开接口与独立的官方长任务研究；不推定闭源 Claude Code 内部机制。
