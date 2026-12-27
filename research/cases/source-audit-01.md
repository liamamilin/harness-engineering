# 源码实证 01：三个 Harness 的单步执行、控制与上下文

审计时间：2026-12-28。证据类型 S（固定 commit 的静态阅读）；并未编译或运行三套产品。选取所能获取的最近提交，不声称是稳定发行版。以文件和行号定位，主张仅限定在该快照。三个项目的术语（turn / step / attempt）不等价。

| 项目 | 固定 commit | 提交时间 UTC | 范围 |
|---|---|---|---|
| Codex | [fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16](https://github.com/openai/codex/commit/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16) | 2026-12-27 17:43:46 | 开放 core，不代表所有云端逻辑 |
| OpenCode | [24069cd333249f55fa7efa7165931ef2b442c5b6](https://github.com/anomalyco/opencode/commit/24069cd333249f55fa7efa7165931ef2b442c5b6) | 2026-12-27 17:51:19 | package.json 标示 2.6.7，非发布版本承诺 |
| Gemini CLI | [65067659da4db7a7f354379b7aa118b3cf2b749a](https://github.com/google-gemini/gemini-cli/commit/65067659da4db7a7f354379b7aa118b3cf2b749a) | 2026-12-24 01:27:36 | 开放 CLI；不能归因于 Antigravity |

直接 Git clone 因 TLS 证书验证失败，改用 GitHub Contents API 按上述 ref 读取。未降低证书验证要求。早期路径（如 OpenCode 的 packages/opencode/src/session/prompt.ts）在本快照不存在；已重新定位实现，避免套用过时教程。

## 1. Codex：模型采样不是 turn，turn 是可持续运行的控制单元

**C-S01** [tasks/regular.rs L45–155](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tasks/regular.rs#L45-L155)：regular task 准备 MCP 依赖、启动输入 hook 并记录输入，再调用 run_turn。常规工作入口与模型调用分开。

**C-S02** [session/turn.rs L626–747](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L626-L747) 及 [L804–859](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L804-L859)：run_turn 循环在允许的边界接收待处理输入，记录变化后的工作环境，捕获 SamplingInput，调用 run_sampling_request，处理采样结果。当前用户纠正可以进入同一 turn 的执行过程，而不是只能另起一个请求。

**C-S03** [turn.rs L3777–3795](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L3777-L3795) 与 [L4262–4285](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L4262-L4285)：对完成的模型输出项调用 handle_output_item_done，取得工具 future 后入队，累计是否还需要下一轮采样；终末处理会收束未完成工具。[tools/router.rs L292–340](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/router.rs#L292-L340) 将 API ResponseItem 解析为工具调用，并有并行能力判断；[L419–500](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/tools/router.rs#L419-L500) 将会话、调用 ID、取消令牌等封装进 invocation。这证明了模型接口、工具路由与执行上下文的分离，而非沙箱本身的完整审计。

**C-S04** [turn.rs L911–943](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L911-L943)、[L986–1069](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L986-L1069)：采样后综合 model_needs_follow_up、pending input 和 resume_prompt 决定继续；读取 context token 状态，允许后台压缩候选，必要时在 turn 内切换窗口；不需要 follow-up 才进入 stop hook。停止不是模型输出一个“完成”字符串。

**C-S05** [turn.rs L1322–1364](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/turn.rs#L1322-L1364)：存在独立的终止 hook 与 after-agent hook；hook 的具体配置、阻断能力和任务验收效果还需复核。

流程（逻辑图，省略扩展及特殊分支）：

```mermaid
flowchart TD
 A[Regular task] --> B[Run turn]
 B --> C[Read accepted input and world state]
 C --> D[Build sampling input]
 D --> E[Stream model response]
 E --> F[Route and settle tool calls]
 F --> G{Need follow-up or pending input}
 G -->|Yes| H[Check context and compact when needed]
 H --> C
 G -->|No| I[Stop hooks and finish]
```

还未验证：每种工具权限判定、thread store 持久化事务边界、不同压缩 backend 的序列化契约以及 App Server 请求与核心事件完整映射。

## 2. Gemini CLI：核心流式事件驱动和独立调度器

**G-S01** [core/client.ts L698–786](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/client.ts#L698-L786)：processTurn 先检查全局会话 turn 数和本次 boundedTurns；按配置走 ContextManager / AgentHistoryProvider，或传统 tryCompressChat 分支。原始可显示输入与送往 API 的投影可以不同。

**G-S02** [core/client.ts L830–916](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/client.ts#L830-L916)：启动和流式消费时调用 loopDetector；第一次发现循环可能尝试恢复，超过限制后退出。选定模型后按模型更新工具声明，调用 Turn.run。[L966–1004](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/client.ts#L966-L1004) 在无工具调用且满足条件时可调用另一个 next-speaker 检查，允许有限次数的继续生成。其作用是对话控制而不是业务验收。

**G-S03** [core/turn.ts L270–290](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/turn.ts#L270-L290)、[L387–393](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/turn.ts#L387-L393)、[L473–527](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/core/turn.ts#L473-L527)：Turn.run 消费 chat stream，解析 functionCalls，构造 ToolCallRequest 事件；此层没有把工具直接执行完。

**G-S04** [CLI useGeminiStream.ts L1700–1718](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/cli/src/ui/hooks/useGeminiStream.ts#L1700-L1718)、[L1780–1805](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/cli/src/ui/hooks/useGeminiStream.ts#L1780-L1805)、[L2169–2209](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/cli/src/ui/hooks/useGeminiStream.ts#L2169-L2209)、[L2341–2402](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/cli/src/ui/hooks/useGeminiStream.ts#L2341-L2402)：交互 CLI 消费工具请求事件，安排调度；完成工具调用后收集 responseParts 并提交后续模型请求。这里分析的是该交互入口，非所有 SDK/headless 流程。

**G-S05** [scheduler/scheduler.ts L530–565](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L530-L565)、[L666–778](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/scheduler/scheduler.ts#L666-L778)：只批处理队列中相邻且判定可并行的调用。单调用依次经过 BeforeTool hook（可修改参数）、policy、安全风险检查与必要的确认；检测到特定风险时，即使 policy 原本 allow 也可改为 ask/deny。执行批准与模型能否提出调用是不同的层次。

流程：CLI 提交 → client.processTurn（历史、预算及模型）→ Turn.run（解析流）→ CLI 收集 tool request → Scheduler（队列、hook、policy、确认、执行）→ responseParts → CLI 提交下一轮。后续需追踪 Scheduler ToolExecutor、审批持久化、非交互模式和 Agent SDK 路径。

## 3. OpenCode：会话控制、逻辑 step 和单次 attempt 明确分离

**O-S01** [runner/index.ts L25–62](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/index.ts#L25-L62) 定义 Fresh、Continue、BetweenTurns 三类位置状态；[runner/llm.ts L100–269](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/llm.ts#L100-L269) 的 drain/advanceToStep 控制 inbox 可交付内容、工作区迁移、空闲边界与逻辑 step 推进。

**O-S02** [runner/llm.ts L311–352](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/llm.ts#L311-L352)、[L400–463](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/llm.ts#L400-L463)：runStep 装配/重载上下文，先估算并判断压缩、必要时重新装配，预计算压缩，检查 agent 步数限制，再调用 attempt；重试、输入超限恢复、媒体失败、签名恢复等拥有独立处理。逻辑 step 不等于一次 HTTP 请求。

**O-S03** [runner/step.ts L87–169](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/step.ts#L87-L169)：attempt 将开始快照与模型请求重叠以降低等待，消费流并发布事件；仅本地 tool-call 在 host 执行，providerExecuted 则不重复执行；最后一步默认阻止额外工具（特定结束工具例外）。[L190–245](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/step.ts#L190-L245) 并行管理工具 fiber，某个工具异常可停止其他工具，等待并分类结束状态。

**O-S04** [runner/step.ts L350–440](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/step.ts#L350-L440)：对中断、未完成工具、快照差异、模型费用及 Step.Ended 等进行结算；是否继续由 endsTurn、lastStep 和 record.needsContinuation 综合判断。[runner/llm.ts L594–618](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/llm.ts#L594-L618) 恢复时识别残留 streaming/running 工具并发布失败，记录其此前是否已执行。这不等于自动回滚外部副作用。

**O-S05** [compaction.ts L307–345](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/compaction.ts#L307-L345)、[L349–375](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/compaction.ts#L349-L375)、[L458–505](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/compaction.ts#L458-L505)：存在手动/自动/overflow 压缩、原生模型压缩和摘要方式；后台摘要按配置预计算，暂不替换前缀以保留缓存，真正切换时核验历史定位及尾部预算；历史变化或尾部过长时废弃候选。预计算不是零成本操作，失败和候选丢弃都可能浪费 token。

流程：Inbox → drain → prepareContext → runStep（压缩检查，构造请求）→ attempt（采样、事件、本地工具及 snapshot）→ settle（结算并判断）→ drain 下一步或 BetweenTurns。服务层、数据库和权限执行器仍需深入。

## 4. 横向抽取：控制不是一个 while(true)

| 机制 | Codex | OpenCode | Gemini CLI |
|---|---|---|---|
| 运行边界 | task / turn / sampling | drain / step / attempt | session / processTurn / Turn + CLI 结果回送 |
| 续跑依据 | model follow-up + mail + resume | 记录续跑条件 + 终止工具 + 步数 | pending tools、next-speaker、预算和 loop detector |
| 工具生命周期 | 输出项、future、router | tool event 与 fiber、结算、快照 | request event、scheduler 状态、policy/confirmation |
| 压缩时机 | 采样后预算检查、后台候选/rollover | step 前判断，后台预计算、核验与替换 | processTurn 内按配置投影/压缩 |

推论 I-01：应将“一个逻辑步骤是否完成”与“请求是否成功”、以及“整个现实任务是否验收通过”分开；否则重试可能重复执行工具，模型停机可能被误判为验收。

推论 I-02：模型输入、会话存档、外部副作用和 UI 显示应拥有不同的数据契约；这是 P03/P07/P12 的交叉约束，并不必然要求不同数据库。

推论 I-03：上下文压缩是成本、连续性、信息损失与请求关键路径之间的调度问题，不能仅用摘要质量评价。

**边界：** 未实测此处代码性能、权限强度、成功率或故障恢复正确性。下一轮应查具体调用链和测试；不能从结构直接认定某产品更优。