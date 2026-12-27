# 案例索引

阶段：首轮官方资料登记（2026-12-28）；源码固定版本深读和实验尚未完成。

| 产品 | 状态 | 优先追踪 |
|---|---|---|
| [Codex CLI / App Server](codex.md) | 官方工程文章初查 | loop、thread、工具和客户端协议 |
| [Claude Code / Agent SDK](claude.md) | 官方文档与长任务研究初查 | hook、会话、跨窗口协作 |
| [Gemini CLI / Antigravity](gemini.md) | 官方架构及迁移页初查 | core/tool/policy、继任产品边界 |
| [OpenCode](opencode.md) | 官方配置和压缩文档初查 | 多模型适配、权限和上下文 |

后续候选：Aider、Goose、Cline、Roo Code、Agent SDK、LangGraph、PydanticAI、OpenHands、SWE-agent、AutoGen、CrewAI 等。先核实项目状态和源码可用性，再进入案例库。

## 固定版本实证
- [三套开源 Harness 的核心执行链、控制与上下文](source-audit-01.md)：固定 Codex、OpenCode、Gemini CLI commit，记录 15 项源码证据；非运行性能测试。
