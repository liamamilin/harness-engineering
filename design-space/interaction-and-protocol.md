# P12：产品接入、交互与生命周期协议 V0.1

原始问题：Agent 不再是同步问答，任务可能跨时间、进程、客户端、设备。怎样使用户、业务服务和执行器对工作状态有一致且可纠正的认识？证据见 [实证 03](../research/cases/source-audit-03.md)、[Claude SDK](../research/cases/claude-sdk-and-long-running.md)、[Antigravity](../research/cases/antigravity.md)。

| 方案 | 输入输出 / 状态归属 | 成本、适配、失效 | 证据 |
|---|---|---|---|
| 阻塞调用（CLI/HTTP） | 请求→最终结果；宿主负责状态与超时 | 批处理简单；连接中断不说明工作失败，长任务看不见过程 | G-D01 |
| 单向结构化流 | 请求→增量消息、tool events、最终状态；消费者组装 UI | 执行可观察；断流、重复、事件乱序；没有双向审批保证 | G-D01、A-S02 |
| 双向 RPC / 事件 | 启动、恢复、取消、用户批准、客户端工具请求；server 拥有运行 | 交互丰富；协议扩展、请求关联、多个客户端竞争、版本兼容 | C-S10、A-S03/04 |
| 异步任务 API + 持久化结果 | submit → task_id；独立 status/events/artifact/approval endpoints | 与长运行 worker 解耦；需鉴权、队列、租约、持久化与回收 | AG-D05、A-D06；具体接口为 I |
| 基于项目与交付物的工作台 | 用户审查计划、变更与证据；项目和执行工作区独立 | 适合工程团队；产物可能过期、看似完成但未验收、多人合并冲突 | AG-D01/02 |

## 核心数据契约（I）

区分 project_id / task_id / session_id / turn_id / attempt_id / tool_call_id / approval_id / artifact_id。不是每系统都需要全套，但不得用一条聊天消息 ID 替代所有实体。每个命令返回接收状态与执行状态；创建 task 接口可用 idempotency key 防重提交。客户端保存 last_seen_cursor，但服务器必须能返回 authoritative snapshot（包含未解决审批、运行中工具及终态），并提供可续传事件或明确缺口提示。

| 发生的事 | 客户端应做 | 禁止假定 |
|---|---|---|
| 事件断开 | 重连，取 authoritative snapshot + 增量；按事件或对象版本去重 | 断连 = 停止 |
| 收到 completed 未见 started | 以完成事件/查询重新建立对象；标记缺失历史 | 协议必然严格配对，见 C-D01 |
| 取消请求已接受 | UI 呈现 cancelling；等待工具结算或未知 | cancel = rollback |
| 进程重启 | 区分可恢复持久任务和失去运行栈的工作；对账 | 有 transcript = 有存活 worker，见 O-S10 |
| 审批被另一客户端回答 | 以服务端已结算 approval_id 为准，不重复回答 | 所有客户端拥有独立批准权 |
| 结果文件存在但验收未通过 | 保留 artifact 及验证失败状态 | 交付 = 成功 |

## 状态/历史投影

C-S09 的 history 和 metadata、G-S09 的 append/rewind、OH-S01 的事件树，各自提示“显示视图”非事实源。历史、索引、UI 状态和外部副作用的 durable/consistency 契约应单独定义。单调 revision/cursor、事件去重、快照与增量衔接是候选通用机制，不认定各产品全部具备；不承诺 exactly-once transport。

组合：小任务从阻塞或 JSONL 起步；要让用户接管、审批与修正时采用双向协议；要让服务持续工作、离线交付时加入持久 worker 与多客户端同步。验证：模拟流丢包/重复/乱序、中途取消、两个用户争抢审批、进程重启、artifact 版本过期；上游协议实测尚未进行。持续恢复见 [P06/P07](control-and-recovery.md)，审批作用域见 [P08](authorization-and-isolation.md)，验收见 [P10](delivery-and-verification.md)。
