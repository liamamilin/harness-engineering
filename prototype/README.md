# 可运行的最小 Harness（标准库 Python）

这是认知 V0.2 的一个组合实现（非生产 Agent）。目标是让人看到各工程契约如何通过实际代码相接，尤其是模型提出结束与独立验收、授权、预算、外部副作用对账之间的关系，而非做一个新的聊天框架。

运行（仓库根目录，Python 3.12.16 实测，无外部依赖；其他版本未验）：

```bash
python -m unittest discover -s prototype -v
```

- [运行代码](minimal_harness.py)：Contract、World、Harness、scripted。
- [测试](test_minimal_harness.py)：正常路径及故障注入。
- [实测记录](../experiments/integrated-harness-results.md)（E-O05）。
- 选型依据：[架构组合](../design-space/architecture-selection.md)。

## 数据和行为

- 任务：不可变 Contract；合同摘要写入 journal.db，恢复时拒绝不同合同。
- 模型：确定性脚本，接收持久步骤历史并返回一个动作。真实模型接入需供给合同、观测和工具描述，并实现 API 错误、消息和能力适配，这里未实现。
- 观察：仅允许读特定键，结果返回步骤历史；不构建上下文检索/压缩。
- 行动：仅 read/write/finish 三个动作；参数和键白名单由执行器判定，不执行模型提供的任意命令。
- 资源：步数为持久记录的模型提案数（拒绝也计入）；写入预算按预留的逻辑操作计数，pending 不释放。不是 token、实际货币、时间或内存硬限额。
- 状态：journal.db 保存任务状态、步骤和操作。world.db 独立保存对象及效果收据；世界侧写与收据同一事务。两个 DB 无跨库原子性。
- 验收：finish 只有独立读取目标值符合合同才接受；否则反馈后继续。unknown 效果阻止循环进入下一步，步数耗尽停止。
- 恢复：先查 pending/unknown 的世界收据，ID 和参数摘要一致才确认；查无不等于可重试，保守阻塞。不实现人工处置流程。

```text
Task contract
  → durable step history → fake model → action schema & authority
  → budget reservation + pending journal → world effect + receipt
  → reconcile / feedback → independent verifier → accepted or bounded stop
```

最小示例（从 prototype 目录启动 Python）：

```python
from tempfile import TemporaryDirectory
from minimal_harness import Contract, Harness, scripted, FINISH, WRITE

with TemporaryDirectory() as d:
    h = Harness(d, Contract())
    try:
        print(h.run(scripted([FINISH, WRITE, FINISH])))
        print(h.steps())
    finally:
        h.close()
```

预计第一步拒绝错误的完成声明，第二步写入目标，第三步通过独立验收。

## 非目标

单 worker、可信 Python 模型替身及单一任务目录；不支持同目录多任务或并行 worker，不声称隔离不可信 Python 代码。测试中的 world 是 SQLite 替身而非真实远程服务；真实服务可能无幂等收据、延迟可见、撤销效果或被其他主体同时更改。原型的验收只保证读到的瞬时目标值，不保证验收后世界永远不变；不支持跨世界原子提交、外部权限、恶意输入、审批、生产计费、真实模型成本和质量。模型替身只返回可 JSON 序列化的动作。生产化需根据实际任务选型，不应直接部署此代码。
