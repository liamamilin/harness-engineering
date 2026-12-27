# Claude Code / Agent SDK / Managed Agents：三个不同层次的 Harness

2026-12-28 查证。S = 固定源码，D = 官方接口或研究披露，I = 工程推论。不能把 SDK wrapper 中可见的控制协议当成 Claude Code 内部核心循环的源码。

## 1. SDK 的开放边界

固定 Python SDK commit [6194733ee06e0a032d1c34afaafe0363d23aeb1e](https://github.com/anthropics/claude-agent-sdk-python/commit/6194733ee06e0a032d1c34afaafe0363d23aeb1e)，2026-12-24，提交标明 v0.2.205。

- **A-S01** [client.py L73–147](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/client.py#L73-L147)：配置权限回调，使用自定义或默认子进程 transport，连接后抽取进程内 MCP server、agent 定义和 hook，把这些组装进 Query。
- **A-S02** [subprocess_cli.py L931–1045](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/transport/subprocess_cli.py#L931-L1045)、[L1107–1125](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/transport/subprocess_cli.py#L1107-L1125)、[L1204–1218](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/transport/subprocess_cli.py#L1204-L1218)、[L1296–1304](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/transport/subprocess_cli.py#L1296-L1304)：启动 Claude Code CLI 并使用 stream-json 输入输出，配置转为 CLI 参数（包括 resume、fork-session）；因此该 SDK 的默认路径是宿主进程控制 CLI 子进程，而不是 Python 自己实现完整 Agent loop。
- **A-S03** [query.py L658–704](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/query.py#L658-L704)：stdout 消息按类型分流，control_response 通过 request_id 唤醒等待者，control_request 启动回调处理，control_cancel_request 取消在途处理；transcript mirror 帧分给持久化路径，不作为普通流事件交给消费者。
- **A-S04** [query.py L852–930](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/query.py#L852-L930)：反向请求派发给 can_use_tool、hook callback 或进程内 MCP，然后带关联 ID 回传成功或错误；已取消请求不回写。具体 hook 回调的信号支持有 TODO，不能假定所有取消自动传播。

逻辑拓扑：宿主应用（Python SDK）↔ stream-json 控制与事件 ↔ Claude Code 子进程 ↔ 模型/工具。部分工具或权限决策可以反向调用宿主。此拓扑解释了同一个 Harness 如何支持 CLI 及应用集成，但不能证明闭源内部提示词、模型调用重试、压缩算法或沙箱实现。

## 2. 可验证的产品公开契约

- **A-D04** [Hooks reference](https://code.claude.com/docs/en/hooks)：生命周期中的前置工具、结束工具及 Stop 等事件允许外部 hook；某些 hook 只给建议或反馈，某些可影响下一步，须按事件解释。特别是 Stop 的否决可以促使模型继续，但它自身不是客观验收。
- **A-D05** [Session cookbook](https://platform.claude.com/cookbook/claude-agent-sdk-05-building-a-session-browser)：公开示范会话 transcript 分叉及 resume；分叉对话历史不等于分叉文件系统。需要工作树或隔离环境，不能用一条 session ID 证明状态一致。
- **A-D06** [Managed Agents migration](https://platform.claude.com/docs/en/managed-agents/migration) 与 [session operations](https://platform.claude.com/docs/en/managed-agents/session-operations)：服务端托管 Agent loop、工具环境及会话；用户程序通过事件返回自定义工具结果或确认；部分 SDK hook 与 turn 限制需移到客户端。不能把 SDK 本地行为自动外推至托管服务。
- 研究边界：上述只证明文档公开接口和 SDK 可见实现，未安装或实跑 Claude Code，内部实现与所有服务端状态事务未知。

## 3. 长任务的外层 Harness：官方研究报告（不等于产品默认）

- **A-D07** [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)，2025-11-26：初始化阶段建立任务清单和环境，后续迭代执行小范围功能，并把进度和 Git 历史留给后续会话。核心障碍是上下文有限导致中断与错误完工判断；单靠压缩并非充分条件。
- **A-D08** [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)，2026-03-24：外层将规划、实施、评价分离，事前协商可检验的 sprint contract，事后从实际运行的应用取证。报告同一 Opus 4.5 游戏编辑器任务，单 Agent 示范约20分钟/$9，完整架构约6小时/$200；虽然展示了较完整的功能，资源预算相差悬殊，不构成等成本因果实验。后续以更强模型简化逐 sprint 机制，提示 Harness 复杂度应随模型-任务组合调整，而非固定越多越好。
- **A-D09** [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler)，2026-02-05：作者报告 16 个 agent、接近 2,000 次会话、约 $20,000 API 成本，通过容器和 Git 协调（任务占用以文件及 Git 合并约束表达）；没有独立总协调 Agent。是早期实验，不等于避免所有任务重复、并行效率线性提升或生产可用。

## 4. 认知补充（I）

外层 Harness 解决的并非“让模型不停输出”，而是跨多次模型运行决定下一项有价值的任务；要有可验收目标、任务状态、环境重建、交接、独立反馈、并发协调和预算约束。可从运行时内置 hook、外部控制协议、独立工作流三种位置注入控制。只有调用协议不能保证质量；只有评估器也不能保证结果真实。

对应 P01/P06/P07/P09/P10/P11/P12/P13/P14。参见 [交付与验证方案](../../design-space/delivery-and-verification.md)。