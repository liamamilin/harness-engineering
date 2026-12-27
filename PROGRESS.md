# 研究进度

## 2026-12-28 初始化
- 已建立项目章程、初始认知 V0.1、14 类问题地图、证据分类和设计空间模板。
- 首轮公开材料：Codex、Claude Code、Gemini CLI、OpenCode。均为官方文档或工程文章初查，未完成固定版本源码审计。
- 确认需覆盖完整生态：运行时、任务环境、长期交付与治理。
- 实验只做设计，未执行。

## 下一轮任务（按顺序）
1. 固定 Codex、OpenCode、Gemini CLI 可获得源码版本；程序路径与代码符号取证，至少跟踪一条完整执行链；记录访问限制。
2. 深入 Claude Code/SDK 的公开文档、hook、会话管理及长期运行论文/文章，区分可见实现与未知。
3. 扩展代表性开源框架和闭源产品（如 Aider、Goose、OpenHands、Antigravity 等），对照任务、执行和环境层。
4. 将案例事实整理为带 ID 的证据表，反推更新问题地图，不强凑现有分类。
5. 逐项形成可复用方案卡，优先 P03/P05/P06/P07/P08/P10，其余补齐。
6. 检查断链、无来源主张和进度，更新本文件并提交。若仍有时间，形成最小实验代码及测试，报告实际运行结果。

每一轮从已完成内容继续，不重复创建相同文件，不宣称未完成研究已经结束。

## 2026-12-28 源码研究第一轮
- 已固定 Codex、OpenCode、Gemini CLI 源码 commit，并阅读三个项目的关键控制流、工具调度和上下文逻辑。新增 [source-audit-01.md](research/cases/source-audit-01.md)，含 15 条源码证据、三套执行链和横向对照。
- 新增 [P06/P07 控制与恢复](design-space/control-and-recovery.md) 与 [P03/P13 上下文压缩调度](design-space/context-scheduling.md) 方案卡；更新案例索引及问题地图的细化项。
- 发现：工作单元、模型请求尝试、工具调用与业务验收必须分开；压缩是投影与时机调度问题；工具恢复需处理不确定副作用。
- 限制：直接 clone 因证书验证失败，使用固定版本 API 阅读；未编译运行上游项目，未做真实模型、性能或恢复实验。初步取证并不代表整个产品实现已审计。
- 提交：源码实证 b0b4d5eb1db702af1982184b54c3a2c244ee31c9；控制恢复 a3f0cdd8d026a2104bbb7e12164d59b06d04ac8f；上下文调度 4ed548b693226ecfce1f6ad90395ff7433b6c80b。

### 下一轮继续（以本清单为准）
1. 深入 Claude Code / Agent SDK 公开文档和长任务实证，另查 Antigravity；将公开行为、官方研究、内部不可见边界分别标注。扩展 Aider、Goose、OpenHands 等代表性开源项目。
2. 进一步追踪已固定三套源码的 tool executor、policy/sandbox、store 与 API 协议，补充 P05/P07/P08/P12 证据，不重复执行链已完成部分。
3. 做独立可运行的最小模拟实验：工具执行后、返回前中断，比较盲目重试和对账/幂等机制；如能实际运行，保存代码、测试和结果。
4. 建统一证据索引并扩展其他问题的可行方案卡，最后综合重构体系及审查引用。

### 同轮实验补充
- 已完成上述下一轮事项 3 的最小模拟原型（下一轮无需重复实现）：[代码](experiments/tool_recovery_demo.py)、[实测结果](experiments/tool-recovery-results.md)。6/6 unittest 通过，12 个策略×故障组合记录。
- 尚需并发、延迟可见、跨进程持久化或真实模型实验；不要将这个确定性模拟误认为三套产品均已验证。

## 2026-12-28 第二轮：接口、长任务、跨产品与验证
- [Claude Agent SDK 与长任务](research/cases/claude-sdk-and-long-running.md)：固定 Python SDK 客户端、公开 hook/会话接口、官方长任务实验；客户端不是闭源 CLI 内核。提交 346b0a9cc5e2ce5aba44945e4dd1fa7ac84fc279。
- [Antigravity](research/cases/antigravity.md)：项目、工作树、远程执行、浏览器、授权与工件的公开证据；内部实现未知。提交 ddc80e2bf0f87e95c41f73fa3d901dad363e601c。
- [源码实证 02](research/cases/source-audit-02.md)：固定 Aider、OpenHands SDK、Goose 源码，分析仓库结构地图、编辑/测试、事件历史/活跃视图、配方声明；Goose 执行循环仍需深读。提交 96bf6849bca0b757f53c0bde12bf4531cfbecda5。
- [知识与行动](design-space/knowledge-and-action.md)（P03/P04/P05）和[交付与验证](design-space/delivery-and-verification.md)（P01/P09/P10/P11/P14）补充机制、取舍、失效及组合；提交 9b38df5ec3cbc2bfc568d845fd0f94a424d5ba67、d98238cc1a7c734587a00e6bd713836af7cdb043。
- [问题地图](cognition/problem-map.md) 细化：任务合同与评估、项目/会话/执行环境/交付物分离、模型能力与编排复杂度的关系；暂保留编号，继续反例检验。已更新案例和方案索引。
- [延迟可见性故障注入](experiments/stale-lookup-results.md)：6/6 测试、12 个组合；3 次查无仍不能区分已提交与未提交，补充恢复契约。代码 c6b5012481167457c930aef4eee163be8df9e421，结果 f3a0e45ded1ceffb1fe490262006c678c7440a4e。本轮无实际模型/上游运行、真实网络、并发或持久化实验；官方实验也不能直接归因为 Harness 单项改进。

### 下一轮优先（以本清单为准）
1. 深追第一批已固定 Codex、OpenCode、Gemini CLI 的 tool executor、policy/sandbox、store 和 API 协议。优先补 P08/P12，查失败路径、权限决策落点和可观察状态，避免重复已有 loop。
2. 为所有已登记证据 ID 构建统一反向索引（文件、类型、固定版本、对应问题及局限），检查重复 ID、断链、跨案例引用。
3. 补齐 P02 模型适配、P08 策略、P12 产品交互和 P13 资源调度专项卡。进一步深读 Goose 执行侧；适度纳入 LangGraph/PydanticAI 等工作流框架对照，而非无限增加产品。
4. 后续实验：并发副作用与 key 负载冲突/保留期、跨进程日志恢复；此前两次确定性模拟勿重复实现。真实模型比较需明确预算、初始环境、模型与验收条件。
5. 根据上述材料重构认知 V0.2，审查覆盖和组合，形成可复用选型指南及验收标准，剩余未知保留在证据缺口清单。

## 2026-12-28 第三轮：权限执行、存档、客户端与证据索引
- [源码实证 03](research/cases/source-audit-03.md)：沿用 Codex、OpenCode V2、Gemini CLI 的原固定 commit，新增 14 条 S、5 条 D。区分目录可见性、资源授权、执行面强制与事后结算；跟踪沙箱扩权、待决审批、历史/索引写入、worker 清理及客户端重连。提交 665579211185d1cd1419e8e4f446d0d30a506852。
- 新增 [P08 授权与隔离](design-space/authorization-and-isolation.md)、[P12 交互与协议](design-space/interaction-and-protocol.md) 方案空间及 [问题地图](cognition/problem-map.md) 第三批校正。提交 d9d432741c5da6939e100983ed6fe8cc7f250c59、0f35b8e4ef291b05c2b7ec30690cbb30f5486688。
- 建立 [统一证据索引](research/evidence-index.md)：75 条产品证据（42 S、33 D），3 条本地实验 O。历史初始 ID 保留；按来源、问题、局限追溯。提交 e7587537bc6d8427a4e572554b7ecfea32bff6a3，实验补充 74c1853a6ca1327188790186fccc8ed5dcc12172。
- [SQLite 并发幂等与提交后进程崩溃](experiments/concurrent-idempotency-results.md)：5/5 unittest 通过；4进程、12次同键调用仅一条效果，真实子进程提交后退出可恢复；TTL 到期产生第二次效果。代码 ac059fc7f303d1b60d5a051afac5f606314397cc，结果 2d892c3a7ef7909a90c41f10f6e1e1e4a7e98915。累计三个本地实验 17/17 测试通过。
- 验收核验：重新读取 31 个仓库文件、解析 30 个不同相对目标路径，无缺失；75 条定义无重复 ID、均被索引收录；方案卡直接及斜杠缩写证据引用均有登记；提交的实验代码与实际运行源码一致。未做所有外部 URL 重爬、上游编译运行、OS 沙箱攻防、真实模型对照或跨系统原子性实验；OpenCode HTTP 桥及 Codex 重连实现仍待查。

### 下一轮优先（以本清单为准）
1. 补齐 P02 模型接入与选择、P13 资源与调度专项，沿既有固定版本追踪模型 provider、请求构造、预算、计费、退避、调度及限流；如接口涉及官方行为核验最新文档，分开 S/D。
2. 深读 Goose 执行侧；以 LangGraph / PydanticAI 等的 checkpoint、确定性/混合控制为反例，适度扩展。每批证据登记到统一索引，已完成产品的未知不要求无限审计。
3. 后续实验优先跨进程任务日志与外部效果对账、cursor/snapshot 的断线恢复，或测上下文/调度确定性策略；真实模型仍需明确预算与公平控制。不要重复三个已完成实验。
4. 开始认知 V0.2 重构：从约束到工程问题，再抽象为层与数据契约，明确 14 个入口的完整覆盖、重叠/依赖和典型应用选型；形成明确可行的最小 harness 与扩展路径。整理证据缺口、实验/验收路线，直到达到可复用设计知识库的停止标准。

## 2026-12-28 第四轮：模型、资源、混合控制与认知 V0.2
- [源码实证 04](research/cases/source-audit-04.md)：沿用 Codex/OpenCode/Gemini CLI/Goose 固定 commit，新增 LangGraph 固定 commit b792412387b682fae4e5468f39e197d6bafccd52。17 条 S、5 条 D，涵盖模型请求适配、路由/传输回退、预算/计费、错误分类、Goose operations 与 LangGraph checkpoint/任务重放。提交 4c14797cee6f44be811e6e0003b92fe15eb02641。
- [P02 模型接入](design-space/model-and-routing.md)、[P13 资源调度](design-space/resource-and-scheduling.md) 已补齐；14 个入口全部有候选方案。提交 e0699a560bd7283299a98389803a1cde591324d3、b6906d3c81da3b9726d8ae0e3064609d1d4f51bb。
- [认知 V0.2](cognition/model-v0.2.md)：由目标和外部状态推导问题，形成三系统范围、五功能平面、三回路、五状态与八工程契约；保留 V0.1 及问题编号，明确方案不等同产品实现。提交 93ef0e8b9f4ba8fc9f3408e2eaa45ea956664d08。
- [资源准入实验 E-O04](experiments/budget-reservation-results.md)：5/5 unittest 通过。4 个并发动作事后计费在 10 单位限额下产生 16 单位，原子预留准入产生 8 单位；真实费用超预留上界仍能超限，未知费用先保留暴露。代码 3580784b24fb8b9691506a2d03eff99b04bf1dde，结果 7304b948e749d3acce3c30eeb8cd846a3d94c16d。累计 22 项测试。
- [统一证据索引](research/evidence-index.md) 累计 97 条产品证据（59 S、38 D）、4 条本地实验 O；表格按 ID 排序，提交 471bf61d6dbb8a86782d13c684cdabd1711d813d。
- 核验 37 个仓库文件、36 个不同相对目标路径、97 条产品定义全部收录、无重复 ID/未登记的方案或认知引用；本地实际执行代码与提交内容一致。未做全部外链重爬、真实模型/生产比较、LangGraph saver 与 Goose 外部状态机完整审计或实际账单验证。

### 下一轮优先（以本清单为准）
1. 进入组合和落地阶段：以 V0.2 八契约为骨架，创建可复用的选型决策树、架构组合手册（至少短文本/研究、编程、固定业务流程、长时无人值守、多人/多 Agent）；明确升级触发条件、成本、失败边界、技术栈角色及何时不需要某模块。
2. 构建可运行的最小 Harness 原型（模拟模型、可控本地工具、合同、策略、预算、状态、验收，非真实生产 Agent）；通过故障注入验证可控循环、验收与恢复，避免重做既有四个实验。若时间有限，先实现核心契约及实际测试。
3. 按章程逐项验收方案覆盖、证据可追溯、术语清楚、未知与不足、组合自洽与能否指导实践；补必要缺失而不无限增加产品。PydanticAI 是可选反例，已有 LangGraph 已提供工作流差异；只有新机制有价值时再查。
4. 完成一轮最终交叉审查与用户可直接阅读的入口，明确 V0.2 阶段停止标准和后续真实模型/生产研究清单。实际模型对照无明确环境与预算，当前不假造实验结论。
