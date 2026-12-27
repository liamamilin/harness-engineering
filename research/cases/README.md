# 案例索引

阶段：已完成首轮官方资料登记与四批固定版本源码取证（2026-12-28）；尚未完成上游运行测试与全链路审计。

| 产品 | 状态 | 优先追踪 |
|---|---|---|
| [Codex CLI / App Server](codex.md) | 已取证 core、sandbox、store、App Server 协议 | loop、thread、工具和客户端协议 |
| [Claude Code / Agent SDK](claude.md) | SDK 固定源码、闭源文档与官方研究 | hook、会话、跨窗口协作 |
| [Gemini CLI / Antigravity](gemini.md) | CLI 固定源码、Antigravity 公开边界 | core/tool/policy、继任产品边界 |
| [OpenCode](opencode.md) | 固定 V2 源码及公开接口 | 多模型适配、权限和上下文 |

已补充 Aider、OpenHands SDK、Goose、LangGraph 四组差异化案例（见下）。后续可按新机制与未解决问题选择 Cline、Roo Code、PydanticAI、SWE-agent、AutoGen、CrewAI 等，不将新增产品数量设为验收目标。

## 固定版本实证
- [三套开源 Harness 的核心执行链、控制与上下文](source-audit-01.md)：固定 Codex、OpenCode、Gemini CLI commit，记录 15 项源码证据；非运行性能测试。

## 补充案例
- [Claude Agent SDK 与长任务](claude-sdk-and-long-running.md)：SDK 客户端固定版本；Claude Code 公共接口与官方实验分层。
- [Antigravity](antigravity.md)：项目、工作树、远程环境、权限、浏览器与交付物；内部实现未公开。
- [源码实证 02：Aider、OpenHands、Goose](source-audit-02.md)：Aider 仓库地图和编辑闭环，OpenHands 事件历史与停止，Goose 配方；非完整运行时审计。

- [源码实证 03：授权、执行、存档和客户端](source-audit-03.md)：沿用三项目 commit，新增 14 条 S、5 条 D；未验证底层平台隔离或完整协议实现。
- [统一证据索引](../evidence-index.md)：按 ID、来源、问题、限制回查。
- [源码实证 04：模型、预算及混合运行时](source-audit-04.md)：三核心项目、Goose 操作组件、LangGraph 固定源码与公开接口，17 S / 5 D。
