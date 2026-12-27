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
