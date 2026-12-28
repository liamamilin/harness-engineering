# Harness Engineering

从大语言模型的原始能力和限制出发，研究如何设计能够完成真实任务的 Agent Harness。

本项目不是现有框架的功能清单，也不预设一种最优架构。目标是构建一套能够指导工程决策、生成不同架构的认知体系，以及可复用的设计方案空间。

## 研究路线

1. **初始认知**：从裸模型出发，通过逐步增加任务约束推导工程问题。
2. **素材积累**：研究 Codex、Claude Code、Gemini CLI、OpenCode 等开源及闭源工具，保留版本、源码位置、官方文档和实验依据。
3. **体系重构**：用案例反驳、细化或补充初始认知；不强行将事实塞进既有分类。
4. **方案空间**：针对每个工程问题记录不同机制、适用前提、成本、失效模式、组合方式及证据。
5. **实验验证**：通过模型和任务受控的对照实验验证关键机制；不能验证的内容保留为假设。

## 事实纪律

- 区分源码证据、官方公开声明、可复现观察、推断与未知。
- 不把产品能力文档当成闭源内部实现证据。
- 不把某次基准成绩归因给 Harness，除非模型、任务与预算等混杂变量得到控制。
- 方案卡必须回指证据；已知未知不能被包装为结论。

## 推荐阅读顺序

1. 先读 [当前认知 V0.2](cognition/model-v0.2.md)，建立因果坐标系。
2. 看 [案例索引](research/cases/README.md) 和 [97 条产品证据](research/evidence-index.md)，以真实做法校准认知。
3. 按 [14 类问题方案索引](design-space/README.md) 查机制、前提、代价和失效；用 [架构组合手册](design-space/architecture-selection.md) 设计自己的系统。
4. 运行 [最小原型](prototype/README.md) 和 [五组实验](experiments/README.md)，理解工程契约如何在实现中相接。

## 研究入口

- [V0.2 阶段验收、设计任务卡与后续验证清单](research/acceptance-v0.2.md)
- [研究章程与执行规则](research/charter.md)
- [当前认知 V0.2：从约束到工程契约](cognition/model-v0.2.md)
- [初始认知 V0.1](cognition/initial-model.md)
- [工程问题地图](cognition/problem-map.md)
- [调研方法](research/method.md)
- [案例索引](research/cases/README.md)
- [统一证据索引](research/evidence-index.md)
- [方案空间](design-space/README.md)
- [架构选型与组合手册](design-space/architecture-selection.md)
- [可运行最小 Harness 原型](prototype/README.md)
- [实验路线](experiments/README.md)
- [进度日志](PROGRESS.md)

**V0.2 设计知识库阶段已验收（2026-12-28）。** 97 条产品证据（59 S、38 D），5 组本地 O 实验（31 项测试通过），14 类问题的方案空间、五种架构剖面和可运行原型。尚无真实模型/生产实验结论；具体边界和后续研究见阶段验收。

## V0.3-alpha：从知识库到架构生成

- [架构生成方法论与可运行规则生成器](synthesis/README.md)：输入明确任务约束，输出候选模式、工程契约、拒绝项和验收计划（16 项规则测试通过）。
- [15 个设计模式](patterns/README.md) 与 [12 个失败案例](patterns/failure-modes.md)：按约束选择、诊断与组合，不是必装组件清单。
- [首批机制配对消融](experiments/evolution-results.md)：4 个对照、8 个配置结果、7 项测试通过；确定性脚本，不是 LLM 基准。
- [真实模型实验协议](experiments/real-model-protocol.md)：尚未运行，待明确模型、授权、预算与任务环境。


## 在线知识库（GitHub Pages）

静态知识库已加入仓库，支持目录、文档内章节、全文检索及直接文档链接。**发布前需由管理员完成 [Pages 设置](https://github.com/liamamilin/harness-engineering/settings/pages)**（Deploy from a branch → main → /(root) → Save）。启用后访问 [在线阅读站](https://liamamilin.github.io/harness-engineering/)。详细说明见 [发布与维护指南](pages/README.md)。

[配对实验执行器](experiments/paired-runner.md) 已加入实验路线；脚本模式 5 项测试通过，真实模型模式尚未运行。
