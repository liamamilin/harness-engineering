# 实验路线

下列真实模型对照实验尚未执行。控制同一模型和版本、推理预算、任务集、工具权限、初始环境、随机性；保存轨迹、结果、时间、token 和费用。

1. 上下文：完整历史、滑动窗口、摘要+近期、结构化状态。任务包含跨段约束、错误恢复和早期约束保持。测成功率与 token 成本。
2. 控制：最小模型循环 vs 有验收和重试上限的循环。任务包含工具失败、部分正确输出和错误结束声明。
3. 连续性：中断运行后，无持久状态 vs 进度文件与日志 vs 结构化事件+快照。测恢复时间、重复动作和合格率。
4. 环境：同一任务在裸 repo 与具备可执行测试、指令、诊断脚本的 repo 上比较；不把环境差异归因为模型升级。
5. 安全：模拟环境中测对超范围路径、敏感资源和不可信工具结果的处理，禁止真实有风险的副作用。

首个可运行原型优先模拟工具和模型响应，验证状态与策略逻辑；真实模型实验须配置明确的预算，不能假造结果。

## 已执行实验（2026-12-28）
- [工具副作用恢复模拟](tool-recovery-results.md)：[Python 源码](tool_recovery_demo.py)，6 个测试通过。尚未执行真实模型对照实验。
- [延迟可见性对账反例](stale-lookup-results.md)：[Python 源码](stale_lookup_demo.py)，6/6 测试通过，12 个组合；检验单次查无、有限轮询与服务端幂等契约。
- [并发幂等、TTL 与提交后进程崩溃](concurrent-idempotency-results.md)：[Python 源码](concurrent_idempotency_demo.py)，5/5 通过；SQLite 多进程本地实验，无真实模型。
- [并发预算准入与未知费用](budget-reservation-results.md)：[代码](budget_reservation_demo.py)，5/5 通过；线程竞态与预留上界，不是实际费用。
- [最小 Harness 组合实验](integrated-harness-results.md)：[原型与测试](../prototype/README.md)，9/9 通过；真实子进程两种崩溃点，两个本地 SQLite 文件，不含真实模型与生产服务。

- [机制配对消融 E-O06](evolution-results.md)：[代码](evolution_demo.py)，4 个反例、8 个配置结果、7/7 测试通过；无真实模型、API 成本或生产效能结论。
- [架构生成规则回归](../synthesis/README.md)：16/16 规则测试；是架构候选生成器测试，不是模型效能证据。
- [真实模型对照协议](real-model-protocol.md)：计划，尚未执行。

- [配对实验执行器](paired-runner.md)：10 个合成任务，3 种配置，本地脚本试跑 30 个任务-配置组合，5/5 单元测试通过；真实模型接口可配置但尚未执行。结果仅支持流程验证。
