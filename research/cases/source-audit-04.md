# 源码实证 04：模型接入、路由、资源控制与混合运行时

2026-12-28；沿用 [实证 01](source-audit-01.md) 的 Codex、OpenCode V2、Gemini CLI 固定 commit，并沿用 [实证 02](source-audit-02.md) Goose commit。新增 LangGraph 固定 [b792412387b682fae4e5468f39e197d6bafccd52](https://github.com/langchain-ai/langgraph/commit/b792412387b682fae4e5468f39e197d6bafccd52)。S 是指定版本静态取证，D 是官方文档，I 是设计推论；未运行上游项目，不能据此比较模型质量/吞吐/成本。

## 1. Codex：供应商接口、重试与资源闸门

- **C-S11** [lib.rs L119–148](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/model-provider-info/src/lib.rs#L119-L148)：这个快照的 WireApi 枚举仅接受 Responses，旧 chat 配置被明确拒绝。支持模型供应商不等于支持任意 wire API；接口兼容需检验工具调用、事件、历史、取消及收费语义，而不是只有 endpoint 能响应。
- **C-S12** [responses_retry.rs L134–200](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/responses_retry.rs#L134-L200)、[responses_retry.rs L203–246](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/responses_retry.rs#L203-L246)：区分采样和压缩请求；错误的可重试性、服务端 retry-after 与供应商重试上限决定等待。满足条件可从 WebSocket 切换 HTTPS，切换不绕开服务端 deadline；可选 unbounded connection retries 有适用判断，post-turn 远程压缩另有限额。传输切换不是模型降级，不建议复制无截止的连接重试。
- **C-S13** [rollout_budget.rs L13–39](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/rollout_budget.rs#L13-L39)、[rollout_budget.rs L58–113](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/rollout_budget.rs#L58-L113)：host runtime 拥有自己的预算政策，线程共享 work gate；检查可拒绝新的工具/压缩，提醒只是上下文反馈，不能替代实际准入控制。
- **C-S14** [rollout_budget.rs L116–150](https://github.com/openai/codex/blob/fbcfc5c19f3a8a77f6c282f4ef7a792c1849fc16/codex-rs/core/src/session/rollout_budget.rs#L116-L150)：采样用量区分未入账、已入账与已入账但超限；错误的 hook 单价不抹除其他贡献。只证明结算接口与错误处理，不证明所有外部费用均可在调用前精确保留或平台计费一致。

## 2. OpenCode V2：供应商适配、请求准备和费用来源

- **O-S11** [provider.ts L53–96](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/provider.ts#L53-L96)、[provider.ts L100–134](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/provider.ts#L100-L134)：provider package 可以内置、已安装或按条件安装；provider 专用设置和模型继承分离；header timeout、chunk timeout 和全请求 timeout 分开，默认值根据模型家族变化。注释中供应商原因仅为代码作者说明。
- **O-S12** [model-request.ts L488–534](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/model-request.ts#L488-L534)、[model-request.ts L540–579](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/model-request.ts#L540-L579)：准备请求时工具 schema 深拷贝，经 hook 后只保留能映射真实工具定义者；拆分通用 generation options 与 native options；应用 output limit、session affinity、cache TTL，按模型 capabilities 过滤不支持媒体并控制 inline media；移除存档 metadata。不能认为所有 provider 完整支持通用抽象。
- **O-S13** [retry.ts L30–74](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/runner/retry.ts#L30-L74)：基于 ModelRetry 判定，hook 可改变是否重试或合法 delay；先发布 RetryScheduled 事件，再等待剩余时间。此层是逻辑重试接口，不代表没有其他 transport/provider 重试层。
- **O-S14** [usage.ts L11–35](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/usage.ts#L11-L35)、[usage.ts L43–79](https://github.com/anomalyco/opencode/blob/24069cd333249f55fa7efa7165931ef2b442c5b6/packages/core/src/session/usage.ts#L43-L79)：拆分非缓存输入、可见输出、推理、缓存读写；catalog fallback 按 context tier 估算费用，而由 provider 报告的成本（含 0）优先。记录用 contextTokens 调整输入统计，费用仍按 billed token 计算；不能把预估金额或缺失价格等同于真实账单。
- **O-D02** [官方 Providers](https://opencode.ai/docs/providers)（2026-12-28 查阅）：公开说明三类 timeout 的配置语义，与 O-S11 一致；不将文档当任何第三方 provider SLA。

## 3. Gemini CLI：不同的路由目的与失败后选择

- **G-S10** [modelRouterService.ts L39–67](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/routing/modelRouterService.ts#L39-L67)、[modelRouterService.ts L75–134](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/routing/modelRouterService.ts#L75-L134)：组合策略先判断 fallback、override、approval mode，再按配置选择分类器、最终默认；记录模型选择理由、延迟与异常。路由本身消耗时间，可能需要额外模型；不能假设分类器正确或所有分支启用。
- **G-S11** [handler.ts L35–98](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/fallback/handler.ts#L35-L98)、[handler.ts L112–144](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/fallback/handler.ts#L112-L144)：先根据可用性和政策挑候选；silent 路径与用户选择分开，retry_always 与 turn-scoped retry_once 的状态迁移不同。一次替换不等于会话长期选择。
- **G-S12** [retry.ts L284–322](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/utils/retry.ts#L284-L322)、[retry.ts L370–450](https://github.com/google-gemini/gemini-cli/blob/65067659da4db7a7f354379b7aa118b3cf2b749a/packages/core/src/utils/retry.ts#L370-L450)：可取消重试，尝试上限可随 availability policy，区分 terminal quota / model not found 与短时容量耗尽。交互/无人值守的策略不同；持续 429 可以交给 fallback handler，不应看到任意 429 即降级或加并发。
- **G-D03** [官方 model routing](https://geminicli.com/docs/cli/model-routing/) 与 [model selection](https://geminicli.com/docs/cli/model/)（2026-12-28 查阅）：公开用户选择优先级、同一 turn 或 session 的 fallback、可选本地分类模型；主模型参数并不覆盖所有 subagent 的模型。账户、模型套餐或继任产品机制不从此推断。

## 4. Goose：运行流程本身可以由操作组件构成

- **GO-S03** [state_machine_builder.rs L174–240](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/state_machine_builder.rs#L174-L240)、[state_machine_builder.rs L242–269](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/state_machine_builder.rs#L242-L269)：state machine builder 按配置组装 final output、tool approval、skills、recipe、tool deferral、subagent（并发上限）、steering、工具历史压缩、retry、stop hook、max turns 等 operation，再加入 inference step。不是把所有行为都交给 LLM 的 while loop；未审计外部 oi_kit agent 状态机 crate 运行语义。
- **GO-S04** [services.rs L1002–1026](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1002-L1026)、[services.rs L1127–1150](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1127-L1150)、[services.rs L1175–1234](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1175-L1234)：服务层组装运行配置、取得 turn guard、更新会话并保存输入，随后开始 turn；resume_turn 识别持久会话中的待确认及未应用回复，一部分曾用 agent provider 的会话无法继续。持久化审批不等于所有运行栈可重建。
- **GO-S05** [provider_manager.rs L88–133](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/provider_manager.rs#L88-L133)：按 session 获取 backend，区分 provider 与 agent backend；对话中取得对应 provider 的先前 session ID 供其继续。适配范围不仅是模型调用，还可能委托另一个 agent（该 backend 内部未审计）。
- **GO-S06** [services.rs L1044–1067](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1044-L1067)、[services.rs L1140–1175](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/agents/services.rs#L1140-L1175)：用户事件边界和内部运行分开；可保存 schedule_id 并启动后台会话命名，真实调度策略仍需独立审计。

## 5. LangGraph：工作流与 Agent 自由循环是可组合的

- **LG-S01** [_runner.py L588–628](https://github.com/langchain-ai/langgraph/blob/b792412387b682fae4e5468f39e197d6bafccd52/libs/langgraph/langgraph/pregel/_runner.py#L588-L628)：执行器向 put_writes 写入任务取消、interrupt、异常或正常结果，还可标记没有业务输出的完成任务；它记录的任务完成不同于外部世界效果确认。
- **LG-S02** [_loop.py L492–548](https://github.com/langchain-ai/langgraph/blob/b792412387b682fae4e5468f39e197d6bafccd52/libs/langgraph/langgraph/pregel/_loop.py#L492-L548)、[_loop.py L679–705](https://github.com/langchain-ai/langgraph/blob/b792412387b682fae4e5468f39e197d6bafccd52/libs/langgraph/langgraph/pregel/_loop.py#L679-L705)：put_writes 将任务写入 pending 集合，非 exit durability 且有 checkpointer 时进入持久化路径；tick 在条件满足时重新应用 pending writes。未验证任意 checkpointer 的事务和断电保证。
- **LG-D01** [官方 persistence](https://docs.langchain.com/oss/python/langgraph/persistence)（2026-12-28 查阅）：提供线程 scoped checkpoint 与跨线程 store 的不同保存范围，前者用于恢复 graph state，后者用于应用数据。
- **LG-D02** [官方 Functional API](https://docs.langchain.com/oss/python/langgraph/functional-api)（同日）：恢复从入口重放并复用已保存的任务结果，而非任意 Python 行继续；未完成任务可能再执行，建议将副作用放在独立任务并实现幂等。与本项目 E-O01/02/03 的反例相符。
- **LG-D03** [官方 overview](https://docs.langchain.com/oss/python/langgraph/overview)（同日）：手写节点与模型节点可混合。Graph 指定流程边界，不代表节点输出无随机性或可自动验收。

## 6. 抽取设计问题（I）

- I-06：初选路由、故障 fallback、辅助模型分工、传输 fallback、跨 agent backend 委派是不同机制。必须记录实际调用的模型与版本/能力、失败原因、路由作用域和费用来源。
- I-07：预算提醒、预算准入、用量计量、账单结算、重试 deadline 是五个不同控制点；可并行执行时仅在返回后统计可能超预算。未知费用不应当作零。
- I-08：可续跑工作的最小单位不等于一步推理、更不等于连续函数栈。组合式 operations 和 graph checkpoints 提供不同的确定性边界；未完成副作用仍要对账。

相关设计：[P02 模型适配](../../design-space/model-and-routing.md)、[P13 资源调度](../../design-space/resource-and-scheduling.md)。上游代码未运行；本轮仅取样模型/资源和运行机制，未全面查 provider 生态、Goose 完整 scheduler、LangGraph 所有 saver 或闭源实现。
