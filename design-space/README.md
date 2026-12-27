# 设计方案空间

本阶段是待验证的候选，不是最终结论。每个机制卡须满足：问题、触发条件、输入输出、状态、算法、资源和权限前提、失败模式、替代与组合、产品案例与证据、验证计划。

| 问题入口 | 代表性机制 | 关键取舍 |
|---|---|---|
| [P01 目标与任务](delivery-and-verification.md) | prompt/澄清、规格、配方、验收合同 | 明确性 vs 探索成本 |
| [P02 模型接入](model-and-routing.md) | 原生 API、兼容层、适配器、模型路由 | 功能保真 vs 可移植性 |
| [P03 上下文](knowledge-and-action.md) | 全量/滑窗、摘要、检索、结构化状态、按需规则 | 保真 vs 成本；[压缩时机](context-scheduling.md) |
| [P04 观察](knowledge-and-action.md) | 权威读取、搜索回查、探针、事件/轮询 | 新鲜度 vs 完整性、时延 |
| [P05 工具](knowledge-and-action.md) | 函数、动态发现、通用 shell、领域专用、局部编辑 | 表达力 vs 可控性 |
| [P06 控制](control-and-recovery.md) | 自主循环、DAG、状态机、混合控制 | 灵活性 vs 可证明边界 |
| [P07 连续性](control-and-recovery.md) | 重跑、进度文件+Git、checkpoint、事件重放、效果账本 | 恢复精度 vs 复杂度 |
| [P08 策略](authorization-and-isolation.md) | 白名单、资源规则、审批、沙箱、临时授权 | 生产效率 vs 行动风险 |
| [P09 并发](delivery-and-verification.md) | 串行角色、子任务、工作树、持久队列 | 并发收益 vs 冲突、重复劳动 |
| [P10 验收](delivery-and-verification.md) | 测试、端到端、独立评估、人类、混合门 | 判据覆盖 vs 误判与成本 |
| [P11 环境](delivery-and-verification.md) | 规则与测试、预制环境、账本、工件 | 可复现与可见性 vs 维护 |
| [P12 交互](interaction-and-protocol.md) | 阻塞、单向流、双向 RPC、异步 API、工作台 | 可接管性 vs 协议复杂度 |
| [P13 资源](resource-and-scheduling.md) | 上限、预留结算、退避、层级预算、队列 | 完成率 vs 时间与风险暴露 |
| [P14 改进](delivery-and-verification.md) | 人工复盘、离线对照、灰度、知识升级 | 收益 vs 维护、过拟合与风险 |

案例证据初步映射见 research/cases。每个问题至少提供三种实际可行、有来源或明确标为设计假设的候选机制，处理组合依赖，不重复罗列同义机制。

## 已扩展的方案空间
- [P06/P07 控制与恢复](control-and-recovery.md)：运行边界、状态与副作用恢复。
- [P03/P13 上下文压缩调度](context-scheduling.md)：同步、后台、overflow 与原生压缩。
- [P03/P04/P05 知识获取与行动](knowledge-and-action.md)：仓库地图、按需观察、工具粒度与反馈。
- [P01/P09/P10/P11/P14 交付与验证](delivery-and-verification.md)：任务合同、工作分配、独立评估、环境与反馈。

- [P08 授权与隔离](authorization-and-isolation.md)：目录、资源决策、执行面、扩权及审计。
- [P12 产品接入与协议](interaction-and-protocol.md)：双向交互、事件与快照、生命周期及交付物。

- [P02 模型接入与选择](model-and-routing.md)：适配、能力矩阵、初选与 fallback。
- [P13 资源、预算与调度](resource-and-scheduling.md)：准入、预留结算、重试、调度和恢复。

14 个问题入口已有方案覆盖，已形成 [架构选型与组合手册](architecture-selection.md)，已完成 [V0.2 阶段验收](../research/acceptance-v0.2.md)。现有卡是设计候选，不代表全部上游已实测。证据 ID 见 [统一索引](../research/evidence-index.md)。
