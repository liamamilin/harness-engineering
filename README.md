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

## 研究入口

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

当前已建立四批产品实证、14 个问题的候选方案空间、统一证据索引及可执行小实验；架构选型与最小原型已完成，继续最终交叉验收，认知模型不视为最终结论。