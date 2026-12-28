# 统一证据索引 V0.1

更新：2026-12-28。共 97 条产品证据（59 S、38 D），另有六条本地实验 O；推论 I 单独记录，不视为实证。编号保留历史兼容（C01/A01/G01/O01 等初始编号均为 D；A-D04 等沿用既有）。每行的案例链接指向原始主张、完整多来源与限定；来源栏只列首要链接。D 中固定仓库说明有 commit 但仍是文档，不计 S。P 编号见 [问题地图](../cognition/problem-map.md)。

| ID | 类型 | 机制 | 案例 | 来源 / 版本 | 对应问题 | 局限 |
|---|---|---|---|---|---|---|
| A-D04 | D | hooks | [原记录](cases/claude-sdk-and-long-running.md) | [官方，12-28查阅](https://code.claude.com/docs/en/hooks) | P06 P08 P10 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-D05 | D | 会话分支/恢复 | [原记录](cases/claude-sdk-and-long-running.md) | [官方，12-28查阅](https://platform.claude.com/cookbook/claude-agent-sdk-05-building-a-session-browser) | P07 P12 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-D06 | D | Managed Agents session | [原记录](cases/claude-sdk-and-long-running.md) | [官方，12-28查阅](https://platform.claude.com/docs/en/managed-agents/migration) | P07 P09 P12 P13 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-D07 | D | 初始化/续跑进度 | [原记录](cases/claude-sdk-and-long-running.md) | [官方，12-28查阅](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | P01 P07 P10 P11 P13 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-D08 | D | 规划/实施/评价 | [原记录](cases/claude-sdk-and-long-running.md) | [官方，12-28查阅](https://www.anthropic.com/research/harness-design-long-running-apps) | P01 P02 P09 P10 P13 P14 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-D09 | D | 并行编译器实验 | [原记录](cases/claude-sdk-and-long-running.md) | [官方，12-28查阅](https://www.anthropic.com/research/building-c-compiler) | P09 P10 P11 P13 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-S01 | S | SDK transport 入口 | [原记录](cases/claude-sdk-and-long-running.md) | [6194733ee06e](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/client.py#L73-L147) | P05 P08 P12 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-S02 | S | subprocess transport | [原记录](cases/claude-sdk-and-long-running.md) | [6194733ee06e](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/transport/subprocess_cli.py#L931-L1045) | P12 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-S03 | S | 控制请求与权限 | [原记录](cases/claude-sdk-and-long-running.md) | [6194733ee06e](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/query.py#L658-L704) | P07 P08 P12 | SDK 源码不等于闭源 CLI；文档非实现 |
| A-S04 | S | hook/MCP 处理 | [原记录](cases/claude-sdk-and-long-running.md) | [6194733ee06e](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/query.py#L852-L930) | P05 P08 P12 | SDK 源码不等于闭源 CLI；文档非实现 |
| A01 | D | How Claude Code works | [原记录](cases/claude.md) | [官方，12-28查阅](https://code.claude.com/docs/en/how-claude-code-works) | P03 P04 P05 P07 | SDK 源码不等于闭源 CLI；文档非实现 |
| A02 | D | Hooks | [原记录](cases/claude.md) | [官方，12-28查阅](https://code.claude.com/docs/en/hooks) | P06 P08 P10 | SDK 源码不等于闭源 CLI；文档非实现 |
| A03 | D | Effective harnesses for long-running agents | [原记录](cases/claude.md) | [官方，12-28查阅](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | P07 P10 P11 P13 | SDK 源码不等于闭源 CLI；文档非实现 |
| AG-D01 | D | project/worktree | [原记录](cases/antigravity.md) | [官方，12-28查阅](https://antigravity.google/docs/projects/) | P08 P09 P11 P12 | 闭源公开说明，内部未知 |
| AG-D02 | D | 交付工件 | [原记录](cases/antigravity.md) | [官方，12-28查阅](https://antigravity.google/docs/getting-started/) | P01 P10 P12 | 闭源公开说明，内部未知 |
| AG-D03 | D | 浏览器观察 | [原记录](cases/antigravity.md) | [官方，12-28查阅](https://antigravity.google/docs/browser/?tab=ide) | P04 P05 P10 | 闭源公开说明，内部未知 |
| AG-D04 | D | 动作/目标权限 | [原记录](cases/antigravity.md) | [官方，12-28查阅](https://antigravity.google/docs/permissions/) | P05 P08 | 闭源公开说明，内部未知 |
| AG-D05 | D | 远程执行与代理 | [原记录](cases/antigravity.md) | [官方，12-28查阅](https://antigravity.google/docs/remote-agents/) | P08 P11 P12 P13 | 闭源公开说明，内部未知 |
| AG-D06 | D | 产品入口 | [原记录](cases/antigravity.md) | [官方，12-28查阅](https://antigravity.google/docs/features/) | P09 P12 P13 | 闭源公开说明，内部未知 |
| AI-S01 | S | 仓库图与排名 | [原记录](cases/source-audit-02.md) | [5dc9490bb35f](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/repomap.py#L365-L400) | P03 P04 | 静态编辑/地图路径 |
| AI-S02 | S | 地图 token 预算 | [原记录](cases/source-audit-02.md) | [5dc9490bb35f](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/repomap.py#L629-L706) | P03 P13 | 静态编辑/地图路径 |
| AI-S03 | S | Architect/Editor | [原记录](cases/source-audit-02.md) | [5dc9490bb35f](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/coders/architect_coder.py#L6-L48) | P02 P05 P09 | 静态编辑/地图路径 |
| AI-S04 | S | lint/test 反馈 | [原记录](cases/source-audit-02.md) | [5dc9490bb35f](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/coders/base_coder.py#L925-L944) | P05 P10 P14 | 静态编辑/地图路径 |
| C-D01 | D | 尽力重连 | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/app-server/README.md#L61-L69) | P07 P12 | 开放 CLI/core，不代表云端 |
| C-D02 | D | 存储接口说明 | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/thread-store/README.md#L7-L35) | P07 | 开放 CLI/core，不代表云端 |
| C-S01 | S | regular task 入口 | [原记录](cases/source-audit-01.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tasks/regular.rs#L45-L155) | P06 | 开放 CLI/core，不代表云端 |
| C-S02 | S | turn 输入与采样 | [原记录](cases/source-audit-01.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L626-L747) | P03 P06 P12 | 开放 CLI/core，不代表云端 |
| C-S03 | S | 工具路由/future | [原记录](cases/source-audit-01.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L3777-L3795) | P05 P06 | 开放 CLI/core，不代表云端 |
| C-S04 | S | 续跑、压缩与停止 | [原记录](cases/source-audit-01.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L911-L943) | P03 P06 P13 | 开放 CLI/core，不代表云端 |
| C-S05 | S | 终止 hook | [原记录](cases/source-audit-01.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L1322-L1364) | P06 P10 | 开放 CLI/core，不代表云端 |
| C-S06 | S | 初次批准要求 | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L145-L209) | P05 P08 | 开放 CLI/core，不代表云端 |
| C-S07 | S | 沙箱 attempt | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L211-L262) | P08 P11 | 开放 CLI/core，不代表云端 |
| C-S08 | S | 沙箱拒绝后重试 | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/orchestrator.rs#L366-L434) | P06 P07 P08 | 开放 CLI/core，不代表云端 |
| C-S09 | S | 历史/metadata 写入 | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/thread-store/src/live_thread.rs#L302-L358) | P07 P12 | 开放 CLI/core，不代表云端 |
| C-S10 | S | 类型化双向协议 | [原记录](cases/source-audit-03.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/app-server-protocol/src/protocol/common.rs#L605-L624) | P08 P12 | 开放 CLI/core，不代表云端 |
| C-S11 | S | 供应商 wire API | [原记录](cases/source-audit-04.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/model-provider-info/src/lib.rs#L119-L148) | P02 | Codex 开放 model-provider-info |
| C-S12 | S | 错误分类、退避、传输 fallback | [原记录](cases/source-audit-04.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/responses_retry.rs#L134-L200) | P02 P06 P13 | 固定快照，未运行 |
| C-S13 | S | 共享 work gate 与预算提醒 | [原记录](cases/source-audit-04.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/rollout_budget.rs#L13-L39) | P06 P13 | host 政策不一定公开 |
| C-S14 | S | 用量入账状态 | [原记录](cases/source-audit-04.md) | [fbcfc5c19f3a](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/rollout_budget.rs#L116-L150) | P02 P13 | 非外部账单证明 |
| C01 | D | Unrolling the Codex agent loop | [原记录](cases/codex.md) | [官方，12-28查阅](https://openai.com/index/unrolling-the-codex-agent-loop/) | P02 P03 P05 P06 | 开放 CLI/core，不代表云端 |
| C02 | D | Unlocking the Codex harness | [原记录](cases/codex.md) | [官方，12-28查阅](https://openai.com/index/unlocking-the-codex-harness/) | P07 P12 | 开放 CLI/core，不代表云端 |
| C03 | D | Harness engineering | [原记录](cases/codex.md) | [官方，12-28查阅](https://openai.com/index/harness-engineering/) | P10 P11 P14 | 开放 CLI/core，不代表云端 |
| G-D01 | D | headless 事件 | [原记录](cases/source-audit-03.md) | [官方，12-28查阅](https://geminicli.com/docs/cli/headless/) | P12 P13 | 开放 CLI，不代表 Antigravity |
| G-D02 | D | policy/trust | [原记录](cases/source-audit-03.md) | [官方，12-28查阅](https://geminicli.com/docs/core/policy-engine/) | P08 P11 | 开放 CLI，不代表 Antigravity |
| G-D03 | D | 公开路由/选择 | [原记录](cases/source-audit-04.md) | [官方，12-28查阅](https://geminicli.com/docs/cli/model-routing/) | P02 P09 P13 | Gemini CLI 文档 |
| G-S01 | S | 历史投影与预算 | [原记录](cases/source-audit-01.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/client.ts#L698-L786) | P03 P07 P13 | 开放 CLI，不代表 Antigravity |
| G-S02 | S | loop detector / next-speaker | [原记录](cases/source-audit-01.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/client.ts#L830-L916) | P02 P06 P13 | 开放 CLI，不代表 Antigravity |
| G-S03 | S | 流解析为请求事件 | [原记录](cases/source-audit-01.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/turn.ts#L270-L290) | P05 P12 | 开放 CLI，不代表 Antigravity |
| G-S04 | S | CLI 回送工具结果 | [原记录](cases/source-audit-01.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/cli/src/ui/hooks/useGeminiStream.ts#L1700-L1718) | P05 P06 P12 | 开放 CLI，不代表 Antigravity |
| G-S05 | S | 调度、hook、策略 | [原记录](cases/source-audit-01.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L530-L565) | P05 P08 P09 | 开放 CLI，不代表 Antigravity |
| G-S06 | S | 执行结果分类 | [原记录](cases/source-audit-03.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L818-L862) | P05 P06 P12 | 开放 CLI，不代表 Antigravity |
| G-S07 | S | 扩权再确认 | [原记录](cases/source-audit-03.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L925-L1027) | P05 P06 P08 | 开放 CLI，不代表 Antigravity |
| G-S08 | S | sandboxManager 执行接点 | [原记录](cases/source-audit-03.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/services/shellExecutionService.ts#L655-L685) | P08 P11 | 开放 CLI，不代表 Antigravity |
| G-S09 | S | JSONL/rewind/写失败 | [原记录](cases/source-audit-03.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/services/chatRecordingService.ts#L320-L365) | P07 P12 | 开放 CLI，不代表 Antigravity |
| G-S10 | S | 组合模型路由 | [原记录](cases/source-audit-04.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/routing/modelRouterService.ts#L39-L67) | P02 P13 | 未测分类质量 |
| G-S11 | S | 可用性与模型 fallback | [原记录](cases/source-audit-04.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/fallback/handler.ts#L35-L98) | P02 P12 P13 | 未测远端服务 |
| G-S12 | S | 分类重试与额度 | [原记录](cases/source-audit-04.md) | [65067659da4d](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/utils/retry.ts#L284-L322) | P02 P06 P13 | 未测实际限流 |
| G01 | D | Core | [原记录](cases/gemini.md) | [官方，12-28查阅](https://geminicli.com/docs/core/) | P02 P03 P05 P07 P08 | 开放 CLI，不代表 Antigravity |
| G02 | D | Tools | [原记录](cases/gemini.md) | [官方，12-28查阅](https://geminicli.com/docs/reference/tools/) | P05 P08 | 开放 CLI，不代表 Antigravity |
| G03 | D | Configuration | [原记录](cases/gemini.md) | [官方，12-28查阅](https://geminicli.com/docs/reference/configuration/) | P03 P08 P13 | 开放 CLI，不代表 Antigravity |
| G04 | D | ACP | [原记录](cases/gemini.md) | [官方，12-28查阅](https://geminicli.com/docs/cli/acp-mode/) | P12 | 开放 CLI，不代表 Antigravity |
| G05 | D | 官网 | [原记录](cases/gemini.md) | [官方，12-28查阅](https://geminicli.com/) | P12 | 开放 CLI，不代表 Antigravity |
| GO-D01 | D | 配方文档 | [原记录](cases/source-audit-02.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/documentation/docs/guides/recipes/recipe-reference.md) | P01 P14 | 配方范围，非运行时验证 |
| GO-S01 | S | 配方 schema | [原记录](cases/source-audit-02.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/recipe/mod.rs#L44-L134) | P01 P05 P09 P14 | 配方范围，非运行时验证 |
| GO-S02 | S | 参数 schema | [原记录](cases/source-audit-02.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/recipe/mod.rs#L182-L212) | P01 | 配方范围，非运行时验证 |
| GO-S03 | S | 操作组件与 inference | [原记录](cases/source-audit-04.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/state_machine_builder.rs#L174-L240) | P03 P05 P06 P09 P13 | 未审计外部状态机 crate |
| GO-S04 | S | turn guard、审批续跑 | [原记录](cases/source-audit-04.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1002-L1026) | P06 P07 P08 P12 | 不代表任意工作可续跑 |
| GO-S05 | S | provider/agent backend | [原记录](cases/source-audit-04.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/provider_manager.rs#L88-L133) | P02 P07 P12 | 对端 agent 未审计 |
| GO-S06 | S | 事件边界、schedule 关联 | [原记录](cases/source-audit-04.md) | [250d77def390](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1044-L1067) | P02 P12 P13 | 非调度器完整审计 |
| LG-D01 | D | checkpointer 与 store | [原记录](cases/source-audit-04.md) | [官方，12-28查阅](https://docs.langchain.com/oss/python/langgraph/persistence) | P03 P07 | 官方文档 |
| LG-D02 | D | 入口重放及幂等 | [原记录](cases/source-audit-04.md) | [官方，12-28查阅](https://docs.langchain.com/oss/python/langgraph/functional-api) | P05 P06 P07 | 官方文档，非生产观察 |
| LG-D03 | D | 确定性/模型节点 | [原记录](cases/source-audit-04.md) | [官方，12-28查阅](https://docs.langchain.com/oss/python/langgraph/overview) | P06 P09 | 官方文档 |
| LG-S01 | S | 任务完成/错误写入 | [原记录](cases/source-audit-04.md) | [b792412387b6](https://github.com/langchain-ai/langgraph/blob/b792412387b682fae4e5468f39e197d6bafccd52/libs/langgraph/langgraph/pregel/_runner.py#L588-L628) | P06 P07 P10 | 未实测 saver |
| LG-S02 | S | pending writes 与 tick | [原记录](cases/source-audit-04.md) | [b792412387b6](https://github.com/langchain-ai/langgraph/blob/b792412387b682fae4e5468f39e197d6bafccd52/libs/langgraph/langgraph/pregel/_loop.py#L492-L548) | P06 P07 | 未实测 saver |
| O-D01 | D | V2 规则文档 | [原记录](cases/source-audit-03.md) | [官方，12-28查阅](https://opencode.ai/docs/permissions) | P08 | 固定 V2 快照，不能外推 V1 |
| O-D02 | D | 供应商 timeout 文档 | [原记录](cases/source-audit-04.md) | [官方，12-28查阅](https://opencode.ai/docs/providers) | P02 P13 | 官方接口 |
| O-S01 | S | inbox 源与位置状态 | [原记录](cases/source-audit-01.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/index.ts#L25-L62) | P06 P12 | 固定 V2 快照，不能外推 V1 |
| O-S02 | S | step、压缩、attempt | [原记录](cases/source-audit-01.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/llm.ts#L311-L352) | P03 P06 P13 | 固定 V2 快照，不能外推 V1 |
| O-S03 | S | 流、执行 fiber | [原记录](cases/source-audit-01.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/step.ts#L87-L169) | P05 P06 P09 | 固定 V2 快照，不能外推 V1 |
| O-S04 | S | 结算及恢复残留工具 | [原记录](cases/source-audit-01.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/step.ts#L350-L440) | P06 P07 P13 | 固定 V2 快照，不能外推 V1 |
| O-S05 | S | 压缩候选 | [原记录](cases/source-audit-01.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/compaction.ts#L307-L345) | P03 P07 P13 | 固定 V2 快照，不能外推 V1 |
| O-S06 | S | 规则与多资源决策 | [原记录](cases/source-audit-03.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/permission/policy.ts#L131-L176) | P08 | 固定 V2 快照，不能外推 V1 |
| O-S07 | S | 管理政策与无人值守 | [原记录](cases/source-audit-03.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/permission.ts#L295-L346) | P08 P13 | 固定 V2 快照，不能外推 V1 |
| O-S08 | S | pending 审批 | [原记录](cases/source-audit-03.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/permission.ts#L378-L434) | P06 P08 P12 | 固定 V2 快照，不能外推 V1 |
| O-S09 | S | 叶级 shell 授权 | [原记录](cases/source-audit-03.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/tool/plugin/shell.ts#L442-L470) | P05 P08 | 固定 V2 快照，不能外推 V1 |
| O-S10 | S | claim 与 worker 清理 | [原记录](cases/source-audit-03.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/store.ts#L338-L356) | P07 P09 P13 | 固定 V2 快照，不能外推 V1 |
| O-S11 | S | provider package/timeout | [原记录](cases/source-audit-04.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/provider.ts#L53-L96) | P02 P13 | V2 固定快照 |
| O-S12 | S | 能力适配、请求与缓存 | [原记录](cases/source-audit-04.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/model-request.ts#L488-L534) | P02 P03 P05 | V2 固定快照 |
| O-S13 | S | 重试决策/事件 | [原记录](cases/source-audit-04.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/retry.ts#L30-L74) | P06 P12 P13 | 未审计所有内层重试 |
| O-S14 | S | 用量与费用来源 | [原记录](cases/source-audit-04.md) | [24069cd33324](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/usage.ts#L11-L35) | P02 P13 | 非实际账单验证 |
| O01 | D | Compaction | [原记录](cases/opencode.md) | [官方，12-28查阅](https://opencode.ai/docs/compaction/) | P03 P07 | 公开文档，非固定版本源码；默认行为需按版本核验 |
| O02 | D | Permissions | [原记录](cases/opencode.md) | [官方，12-28查阅](https://opencode.ai/docs/permissions/) | P08 | 公开文档，非固定版本源码；默认行为需按版本核验 |
| O03 | D | Agents | [原记录](cases/opencode.md) | [官方，12-28查阅](https://opencode.ai/docs/agents/) | P06 P09 | 公开文档，非固定版本源码；默认行为需按版本核验 |
| OH-D01 | D | 会话架构 | [原记录](cases/source-audit-02.md) | [官方，12-28查阅](https://docs.openhands.dev/sdk/arch/conversation) | P07 P12 | SDK，非全部产品 |
| OH-S01 | S | 事件历史与视图 | [原记录](cases/source-audit-02.md) | [29b3f1b7f596](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/state.py#L491-L540) | P03 P07 P12 | SDK，非全部产品 |
| OH-S02 | S | 状态持久化 | [原记录](cases/source-audit-02.md) | [29b3f1b7f596](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/state.py#L783-L828) | P07 | SDK，非全部产品 |
| OH-S03 | S | 运行退出 | [原记录](cases/source-audit-02.md) | [29b3f1b7f596](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/impl/local_conversation.py#L2985-L3024) | P06 P13 | SDK，非全部产品 |

## 观察证据 O

| ID | 实验 | 结果 | 问题 | 局限 |
|---|---|---|---|---|
| E-O01 | [工具副作用恢复](../experiments/tool-recovery-results.md) | 6/6 unittest，12 组合 | P05 P06 P07 | 单线程强一致模拟 |
| E-O02 | [延迟可见性反例](../experiments/stale-lookup-results.md) | 6/6 unittest，12 组合 | P05 P06 P07 | 单线程延迟读模拟 |
| E-O03 | [并发幂等与 TTL](../experiments/concurrent-idempotency-results.md) | 5/5 unittest，12 次并发及进程退出测试 | P05 P06 P07 P08 | SQLite 同库原子效果模拟，无外部服务 |
| E-O04 | [预算准入竞态](../experiments/budget-reservation-results.md) | 5/5 unittest | P06 P13 | 单进程线程合成费用 |
| E-O05 | [最小 Harness 组合](../experiments/integrated-harness-results.md) | 9/9 unittest，两种子进程崩溃点 | P01 P04 P05 P06 P07 P08 P10 P13 | 模拟模型、双 SQLite、单 worker |
| E-O06 | [机制配对消融](../experiments/evolution-results.md) | 7/7 unittest，4 对、8 个配置结果 | P03 P06 P08 P10 | 定义好的脚本与合成任务，非 LLM 或生产效能验证 |

## 推论索引（不计为产品证据）

- I-01/02/03：[实证 01](cases/source-audit-01.md) 的生命周期、数据契约与压缩调度。
- I-04/05：[实证 03](cases/source-audit-03.md) 的分层权限、分离历史/状态/世界效果。
- I-06/07/08：[实证 04](cases/source-audit-04.md) 的路由机制区别、预算控制点及可续跑工作边界。
- 方案卡中 I 是设计推论或候选机制，不是产品已有保证；简写如 C-S01/02 表示 C-S01、C-S02。

待验证：实际平台执行隔离、真实外部协议与跨系统恢复、真实费用、未审计的上游内部实现；模型适配、资源预算、Goose 及工作流框架已有局部证据。无来源主张须标 I/U，不为凑数量分配 S。
