# 源码实证 03：授权、物理执行、存档与客户端

2026-12-28；沿用 [实证 01](source-audit-01.md) 的三个固定 commit（Codex fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16、OpenCode 24069cd333249f55fa7efa7165931ef2b442c5b6、Gemini CLI 65067659da4db7a7f354379b7aa118b3cf2b749a）。通过 Contents API 静态核对；没有运行上游程序或做安全渗透测试。本轮关注控制面与执行面的边界。D 表示公开文档或源码仓库内说明，S 表示所读代码，I 为推论。固定源码不代表所有部署与云服务。

## 1. Codex：批准与沙箱是两个不同的判断

- **C-S06** [orchestrator.rs L145–209](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L145-L209)：按 tool-specific requirement 或默认策略决定跳过、禁止、需批准（含必须人工）。批准上下文携带调用 ID、工具名、取消令牌等；禁止直接返回拒绝，不进入执行。
- **C-S07** [orchestrator.rs L211–262](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L211-L262)、[orchestrator.rs L294–356](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L294-L356)：已批准后仍选择初次执行沙箱，构造权限 profile、workspace roots、平台选型等 SandboxAttempt；执行器管理的沙箱与本地选择不同。不能从批准推断无沙箱。
- **C-S08** [orchestrator.rs L366–434](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L366-L434)、[orchestrator.rs L446–510](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L446-L510)：区分普通执行错误与沙箱拒绝；按批准政策及网络情境判定是否可继续，存在 denied-read 约束时不能直接移除沙箱。补充批准针对具体新作用域；仅受限定条件允许复用原批准。第二次尝试不代表第一轮无副作用。
- **C-S09** [live_thread.rs L302–358](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/thread-store/src/live_thread.rs#L302-L358)、[live_thread.rs L449–463](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/thread-store/src/live_thread.rs#L449-L463)：历史追加先于派生 metadata 更新，部分场景延后 metadata；flush 显式先处理 history 再处理 pending metadata。不能把列表索引当历史提交证明，也未证明断电级跨存储原子性。
- **C-S10** [common.rs L605–624](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/app-server-protocol/src/protocol/common.rs#L605-L624)、[common.rs L2022–2060](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/app-server-protocol/src/protocol/common.rs#L2022-L2060)：thread start/resume/fork 与 server-to-client 的具体命令、文件变更、附加权限及动态工具请求有类型化协议。客户端可成为审批或工具执行主体；协议定义不等于任意客户端自动可靠。
- **C-D01** [README.md L61–69](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/app-server/README.md#L61-L69)（固定仓库说明）：重连正在运行的 thread 时会尽力补发未完成 item 的开始与部分内容，但文档明确不保证所有完成事件都有对应开始通知。消费端不能假设严格配对。这是文档契约，未追踪补发实现。
- **C-D02** [README.md L7–35](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/thread-store/README.md#L7-L35)：本地实现将 canonical history 与 SQLite 可查询 metadata 分离，其他存储实现不一定开放。

执行边界：工具路由 → orchestrator 计算批准要求 → 决策 → 构造 sandbox attempt → 执行 → 成功或分类拒绝 → 在必要且允许时重新批准 → 第二次尝试。网络政策和文件系统约束各自影响执行。尚未核对底层操作系统隔离强度和所有插件路径。

## 2. OpenCode V2：叶级资源授权而非仅隐藏工具

- **O-S06** [policy.ts L131–176](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/permission/policy.ts#L131-L176)：规则末次匹配优先、override/fallback 独立；无匹配为 ask，多资源聚合 deny > ask > allow。fallback（例如已保存批准）不覆盖既定 allow/deny。
- **O-S07** [permission.ts L295–346](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/permission.ts#L295-L346)：先查配置拒绝及 managed policy 硬拒绝，再在符合条件时合并保存的批准，触发 permission evaluate hook。无人值守对需要确认的请求采用额外规则或拒绝；不能静默把所有 ask 当 allow。
- **O-S08** [permission.ts L378–434](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/permission.ts#L378-L434)：创建审批请求、pending map、Deferred 与事件总线；assert 在 deny 时阻断，在 ask 时等待可取消的结果并清理 pending。[model-request.ts L624–642](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/model-request.ts#L624-L642) 在工具执行边界恢复特定交互错误。此处 pending map 不证明重启后待批准请求能恢复。
- **O-S09** [shell.ts L442–470](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/tool/plugin/shell.ts#L442-L470)：shell 先解析目标和授权请求，逐项调用 permission.assert，再进入后续执行逻辑；[tool.ts L624–645](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/tool.ts#L624-L645) 在工具 catalog 构建时还会按整体 action 可达性过滤。[AGENTS.md L53–55](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/tool/AGENTS.md#L53-L55) 的开发说明明确 catalog filtering 不是执行授权。不是 OS 沙箱强度证明，尚未覆盖跨环境执行的所有路径。
- **O-S10** [store.ts L338–356](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/store.ts#L338-L356)、[store.ts L358–428](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/store.ts#L358-L428)：对 session 存在 claim/release/resume count；重启清理失去父进程脚本/handle 的 worker 子树，事务中清除 suspended、doorbell 和 running jobs。说明“有会话存档”和“可续跑所有工作”不同；不证明外部任务被取消或撤销。
- **O-D01** [官方 V2 权限](https://opencode.ai/docs/permissions)（2026-12-28 查阅）：按 action/resource 定义权限，并区分 V1/V2 命名；与所读快照的规则结构相符，不能断言文档所有未来版本细节均已实现。

## 3. Gemini CLI：调度层决策与工具层运行

- **G-S06** [scheduler.ts L818–862](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L818-L862)、[tool-executor.ts L121–204](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/tool-executor.ts#L121-L204)：scheduler 标记 executing 并转交带 call context 的 executor；后者执行 hooks/tool、标记取消/成功/错误、归一化异常。取消结果可能含已取得的输出，因此取消不是回滚。
- **G-S07** [scheduler.ts L925–1027](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L925-L1027)：识别特定 sandbox expansion error，从结果构造新增权限，更新 args 与 invocation、设置 awaiting approval；取消则保留拒绝输出，否则携该权限再次执行。这里只证明存在扩权重试流程，未证明所有调用的执行前无部分副作用。
- **G-S08** [shellExecutionService.ts L655–685](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/services/shellExecutionService.ts#L655-L685)：shell 准备执行时调用 sandboxManager.prepareCommand，传入环境、cwd、配置及 additionalPermissions，再使用其返回的 program/args/env/cwd。此为执行面接点；manager 具体选择与 OS 强制效果需要独立测试。
- **G-S09** [chatRecordingService.ts L320–365](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/services/chatRecordingService.ts#L320-L365)、[chatRecordingService.ts L962–1059](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/services/chatRecordingService.ts#L962-L1059)：JSONL 记录追加和 rewind/patch 投影；磁盘空间不足时禁用记录并告警，重写通过临时文件与 rename，尝试保存旧的不可读文件。日志可重放并不担保操作副作用一致，亦未证实 fsync/断电语义。
- **G-D01** [官方 headless](https://geminicli.com/docs/cli/headless/)（查阅 2026-12-28）：支持最终 JSON 与逐行 JSON 事件；含 metadata、消息、调用、结果、错误、最终统计。仅凭输出协议不能推断双向审批与重连能力。
- **G-D02** [官方政策引擎](https://geminicli.com/docs/core/policy-engine/) 与 [受信任目录](https://geminicli.com/docs/cli/trusted-folders/)（同日查阅）：工具规则及 workspace 配置加载的信任判定是不同层。未将文档归到 Antigravity 实现。

## 4. 跨产品对照

| 维度 | Codex | OpenCode V2 | Gemini CLI |
|---|---|---|---|
| 授权位置 | orchestrator / tool requirement | 具体 tool leaf 的资源授权 | scheduler policy、hook、confirmation |
| 执行面 | sandbox attempt，平台或执行器 | leaf 发起具体环境动作；未审计 OS 隔离 | executor + sandboxManager.prepareCommand |
| 扩权/取消 | 重新批准或受限复用 | pending/Deferred，拒绝与取消分类 | expansion error → 再确认/执行 |
| 存档/续跑 | canonical history 与 metadata，flush 分层 | session/job 生命周期清理 | JSONL 更新/rewind、写失败告警 |
| 产品协议 | typed app-server 双向接口、尽力重连 | 内部事件和审批请求；HTTP 桥未审计 | headless JSONL 公开契约 |

**I-04** 应拆分四道控制：工具目录可见性、参数/资源授权、实际环境强制、运行后结算；任意一道不能替代其余。权限审计要问“哪个主体、针对哪个资源、在何时、以什么 scope、在怎样的执行器内”。

**I-05** 日志、索引、交互事件和外部效果不拥有同一事务；恢复协议必须定义哪些 worker 已死亡、哪些外部操作未知、哪些 UI 事件漏失。一次“恢复会话”不保证任意工具能够继续。

后续：OpenCode 外部 HTTP/事件恢复、Gemini 非交互审批、Codex 实际 OS 沙箱后端及协议补发实现；这些缺口暂不外推。对照方案见 [P08 策略](../../design-space/authorization-and-isolation.md)、[P12 交互与协议](../../design-space/interaction-and-protocol.md)。
