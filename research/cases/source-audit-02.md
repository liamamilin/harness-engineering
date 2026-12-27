# 源码实证 02：Aider、OpenHands SDK、Goose 的差异化机制

2026-12-28。均使用 GitHub 固定 commit 获取源码（S），未运行这些上游产品。选取有差异的设计，不以产品功能多寡排名。

| 项目 | 固定 commit | 取样边界 |
|---|---|---|
| Aider | [5dc9490bb35f9729ef2c95d00a19ccd30c26339c](https://github.com/Aider-AI/aider/commit/5dc9490bb35f9729ef2c95d00a19ccd30c26339c) | 2026-05-22；repo map、编辑、反馈 |
| OpenHands software-agent-sdk | [29b3f1b7f596732e7ef3c75aa9e08fbe6290df49](https://github.com/OpenHands/software-agent-sdk/commit/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49) | 2026-12-27；对话、事件存储、运行 |
| Goose | [250d77def390b48065d22aa8841e1404361b69d8](https://github.com/aaif-goose/goose/commit/250d77def390b48065d22aa8841e1404361b69d8) | 2026-12-24；recipe schema；旧 block/goose 查询失败，改用官方当前仓库 |

## Aider：对代码修改任务专门化，而非追求万能工具

- **AI-S01** [repomap.py L365–400](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/repomap.py#L365-L400) 与 [L466–545](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/repomap.py#L466-L545)：基于代码标记的定义与引用构建多重有向图，用户提及标识符和当前对话文件可提高权重，对引用次数做平方根缩放，再用加权 PageRank 将排序传播到定义。其 repo map 是结构化代码上下文，不是普通对话摘要，也不是完整准确的类型语义分析。
- **AI-S02** [repomap.py L629–706](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/repomap.py#L629-L706)：把重要文件与排名标签合并，迭代选择前缀并测算 token，逼近 map budget；允许一定误差，并非硬上限。对应 P03/P04。
- **AI-S03** [architect_coder.py L6–48](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/coders/architect_coder.py#L6-L48)：Architect 产生自然语言修改提案，可能等待用户确认，再创建 editor coder（可为同一或另一模型），采用指定编辑格式并运行。不是线程并发、多 agent 自主协商或独立 QA，而是串行任务专业化。P02/P05/P06。
- **AI-S04** [base_coder.py L925–944](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/coders/base_coder.py#L925-L944)、[L1585–1623](https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/coders/base_coder.py#L1585-L1623)：应用修改后可自动提交、lint、运行配置的 test；错误可经用户确认回馈模型，并存在最大反思次数。注意：此路径中修改后的 auto_commit 在 lint/test 前发生，不能把有 commit 直接视为质量门通过。

官方 [repo map](https://aider.chat/docs/repomap.html)、[edit formats](https://aider.chat/docs/more/edit-formats.html)、[modes](https://aider.chat/docs/usage/modes.html) 可用于对照，但具体默认以版本为准。编辑格式可选完整文件或结构化差异，成本、定位精度与适配模型能力各不相同。

## OpenHands：事件日志是可重建视图，不是只有聊天记录

- **OH-S01** [state.py L491–540](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/state.py#L491-L540)：通过 append_event 为事件设置 parent_id、写日志、推进 leaf；根据活动分支重建 View，线性新增时只增量重放，切换分支则重新构建。事件树可保存被放弃分支而当前模型只见活动视图。
- **OH-S02** [state.py L783–828](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/state.py#L783-L828)、[L986–1003](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/state.py#L986-L1003) 与 [event_store.py L322–405](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/event_store.py#L322-L405)：区分基态字段写入和事件持久化；字段可批量延迟保存，内部可变对象需显式触发，事件日志有同步和写入边界。不能从自动保存推断外部工具的 exactly-once 或全部事务原子性。
- **OH-S03** [local_conversation.py L2985–3024](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/impl/local_conversation.py#L2985-L3024)、[L3047–3130](https://github.com/OpenHands/software-agent-sdk/blob/29b3f1b7f596732e7ef3c75aa9e08fbe6290df49/openhands-sdk/openhands/sdk/conversation/impl/local_conversation.py#L3047-L3130)：运行前装载 Agent，步骤前可能先产生 condensation 事件，运行循环检查暂停/停滞/结束，Stop hook 可拒绝结束而回馈消息。接口说明本地迭代上限或停滞可能正常返回但状态为 ERROR/STUCK，远端接口异常语义不同。这提醒 SDK 使用者不能只看函数是否抛异常。
- **OH-D01** [Conversation architecture](https://docs.openhands.dev/sdk/arch/conversation) 与 [Persistence](https://docs.openhands.dev/sdk/guides/convo-persistence)：提供 LocalConversation/RemoteConversation、事件/状态和持久化接口契约，用于对照实现。

## Goose：可移植的任务配置是工作流包装，不是固定 DAG

- **GO-S01** [recipe/mod.rs L44–134](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/recipe/mod.rs#L44-L134)：Recipe 数据包含指令、初始 prompt、启用的扩展、模型/temperature/max_turns 设置、参数、结构化响应、sub-recipes 及 retry 设定。SubRecipe 可被要求重复执行时串行。对应 P01/P02/P05/P06/P09/P13。
- **GO-S02** [recipe/mod.rs L182–212](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/crates/goose/src/recipe/mod.rs#L182-L212)：参数包含输入类型、要求、说明、默认值与选项。这是把提示任务抽成可重复、可参数化的运行配置的实例。
- **GO-D01** [固定版本 recipe reference](https://github.com/aaif-goose/goose/blob/250d77def390b48065d22aa8841e1404361b69d8/documentation/docs/guides/recipes/recipe-reference.md) 和[产品官网](https://block.github.io/goose/) 描述 YAML/JSON 工作流包装、MCP/ACP 扩展。当前仅核验 recipe schema 与文档，未追踪底层工具调用实现，也未验证每个选项在运行时的执行语义。

## 抽象差异（I）

Aider 说明任务专门化（表示、编辑、验证）可能比无边界通用执行更合适；OpenHands 说明对话与执行状态的持续性不仅是“保存消息”；Goose 说明可复用配置把指令、模型、工具、结果契约和预算一起打包。三者与 Codex/Claude 通用 Agent 有互补关系，而非单一成熟度排序。

选择性问题：如果任务固定且有结构化接口，是否应采用专门化编辑/搜索工具而不是通用 shell？如果业务有合规要求，是否必须将事件状态持久化、保留版本，隔离外部副作用？如果要把工作交给多个团队，是否需独立可版本化的任务配方？下一步详化 P01/P04/P05/P07/P10/P12 的方案空间。
