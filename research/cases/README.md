# 案例索引

阶段：已完成首轮官方资料登记与两批固定版本源码取证（2026-12-28）；尚未完成上游运行测试与全链路审计。

| 产品 | 状态 | 优先追踪 |
|---|---|---|
| [Codex CLI / App Server](codex.md) | 官方工程文章初查 | loop、thread、工具和客户端协议 |
| [Claude Code / Agent SDK](claude.md) | 官方文档与长任务研究初查 | hook、会话、跨窗口协作 |
| [Gemini CLI / Antigravity](gemini.md) | 官方架构及迁移页初查 | core/tool/policy、继任产品边界 |
| [OpenCode](opencode.md) | 官方配置和压缩文档初查 | 多模型适配、权限和上下文 |

后续候选：Cline、Roo Code、LangGraph、PydanticAI、SWE-agent、AutoGen、CrewAI 等。先核实项目状态和源码可用性，再进入案例库。

## 固定版本实证
- [三套开源 Harness 的核心执行链、控制与上下文](source-audit-01.md)：固定 Codex、OpenCode、Gemini CLI commit，记录 15 项源码证据；非运行性能测试。

## 补充案例
- [Claude Agent SDK 与长任务](claude-sdk-and-long-running.md)：SDK 客户端固定版本；Claude Code 公共接口与官方实验分层。
- [Antigravity](antigravity.md)：项目、工作树、远程环境、权限、浏览器与交付物；内部实现未公开。
- [源码实证 02：Aider、OpenHands、Goose](source-audit-02.md)：Aider 仓库地图和编辑闭环，OpenHands 事件历史与停止，Goose 配方；非完整运行时审计。
