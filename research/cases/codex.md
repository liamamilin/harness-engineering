# Codex：首轮公开资料

证据 D；2026-12-28 访问。尚未固定源码 commit，不声称完成源码审计。

- C01：[Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)（2026-01-23）：官方解释 CLI 的模型调用与循环，可作为追踪上下文组装、工具响应、缓存行为的起点。对应 P02/P03/P05/P06。
- C02：[Unlocking the Codex harness](https://openai.com/index/unlocking-the-codex-harness/)（2026-02-04）：说明 core 负责执行逻辑和线程持久化；App Server 以双向 JSON-RPC 提供线程、turn 和事件等抽象。对应 P07/P12；这是运行逻辑与客户端解耦的案例。
- C03：[Harness engineering](https://openai.com/index/harness-engineering/)（2026-02-11）：文章描述团队如何通过仓库规则、可调用工具、反馈和架构验证支持 Agent 开发。它研究的是工作环境设计，与 Codex Runtime 自身不是同一个层次。对应 P10/P11/P14。
- 源码入口：[openai/codex](https://github.com/openai/codex)。

下一步：锁定版本；追踪入口至一次 turn 的模型请求、工具调度、状态写入、压缩和终止；比较 App Server 协议与核心运行逻辑。云端特有实现保持未知。

**后续进度：** 已固定公开 core 源码并追踪 regular task → run_turn → sampling → 工具 → 继续或 stop hook，证据 C-S01–C-S05 见[源码实证 01](source-audit-01.md)。

第三批：见 [授权、执行、存档与协议](source-audit-03.md) C-S06–C-S10、C-D01/02；云端服务及底层沙箱强度仍未审计。
- [第四批源码实证](source-audit-04.md) C-S11–14：wire API、传输退避与预算控制。
