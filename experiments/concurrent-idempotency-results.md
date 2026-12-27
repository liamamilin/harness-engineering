# 并发幂等与提交后进程崩溃：SQLite 最小实验

证据 E-O03，2026-12-28。继 [强一致恢复](tool-recovery-results.md)、[延迟可见性](stale-lookup-results.md) 后，将服务操作与幂等记录置于一个真实 SQLite 事务。使用标准库多进程与临时文件，无外部服务或账户。

运行 `python experiments/concurrent_idempotency_demo.py`（[源码](concurrent_idempotency_demo.py)）。实际测试退出码 0，5/5 通过。

| 实测情形 | 结果 |
|---|---|
| 4 个进程并发共 12 次同 scope/key/payload 请求 | 1 applied、11 replayed、同一 effect_id，1 条效果记录 |
| 同 scope/key 不同 payload | conflict，无新增效果 |
| 不同 scope 同 key | 各自执行，2 条效果记录 |
| TTL=30，时刻 29 后重试 | replayed |
| 同操作时刻 30 后重试 | 新执行，累积 2 条效果；超过 TTL 不再承诺去重 |
| 子进程提交事务后直接退出（exit 17），新连接重试 | replayed，共 1 条效果 |

机制：事务用 BEGIN IMMEDIATE 串行检查键、摘要匹配和插入效果；成功提交后才返回 receipt，进程死于这个空窗时，持久记录仍能让新请求重放。同一 scope/key 的不同 payload 在有效期内必须拒绝而非返回另一请求的成功。scope 仅是实验字符串，不是租户鉴权证明。

**结论**：幂等性是一份限定操作身份、scope、payload、原子性和有效期的服务端契约，不是某个 HTTP 字段。Harness 的重试窗口不应超出服务端保留期；超过时需独立证据或 unknown，而非盲目继续。对外部不可事务化副作用需另设计对账/补偿，不能把本地事务当跨系统原子提交。

**局限**：这里只测试同一数据库内模拟效果与幂等记录；无真实网络、跨数据库事务、分布式锁、真实模型、断电或文件系统破坏；时间由参数控制。一次运行不证明生产吞吐或任意随机时序。后续可设计 outbox、跨进程任务日志、外部服务延迟/重试组合。设计参考 [P06/P07](../design-space/control-and-recovery.md)。
