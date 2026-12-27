# P02 模型接入、适配与选择（Model Integration & Routing）V0.1

原始问题：模型并非稳定同质的函数。供应商、模型版本、上下文、工具协议、速率、推理设置、数据边界和用量语义都会改变。如何让任务持续获得适合的决策能力，而不是每次事故都重写业务层？证据见 [实证 04](../research/cases/source-audit-04.md)。

## 接入层的可能性空间

| 方案 | 契约 / 适配 | 成本与失效 | 证据 |
|---|---|---|---|
| 绑定单模型与原生 API | 直接使用原生事件、工具、结构化结果、推理设置；适合能力先行 | 开发简单、功能保真；供应商不可用或接口变化时迁移昂贵 | C-S11 |
| 通用 API 兼容层 | 统一 messages/tools/stream，保留原生 options 与可选 capability | 生态广；最低公分母抹平签名、缓存、媒体、server-executed tool 等差异；假兼容更难排错 | O-S11/12 |
| 供应商适配器/插件 | 按 provider + protocol + model_id 选择适配器，封装认证、编码、错误、用量 | 适合多端点和自定义模型；插件信任链、接口维护及回归测试成本 | O-S11/12 |
| 委托另一个 agent backend | 映射为 session、事件、外部工具/权限协商 | 复用现有 Harness，但远端 history/tool/权限不透明，双重循环和计费不易归因 | GO-S05 |

## 选择层的可能性空间

| 方案 | 触发 / 状态 | 成本、边界、失败 | 证据 |
|---|---|---|---|
| 固定模型/版本 | 任务开始即锁定，可配置参数 | 可复现、适合评估/敏感数据；服务中断会停工 | I，C-S11 |
| 用户显式 override | 用户或策略指定当前 turn/session | 可控、易解释；不能假设主模型选择传播给所有子任务 | G-D03 |
| 按任务确定性路由 | 输入类型、工具/媒体能力、风险、预算分类 | 稳定低延迟，但难处理新类别，规则需维护 | G-S10（组合策略），I |
| 模型/分类器动态路由 | 任务特征→候选/置信度，记录 classifier 花费 | 灵活；额外请求、分类错误、漂移；敏感信息可能传给额外端点 | G-S10、G-D03 |
| 故障 fallback | 健康状态、额度、错误类别及用户许可 → turn/session 备选 | 可用性提高，不保证质量；替代模型的窗口、工具、历史和价格要重新评估 | G-S11/12 |
| 阶段专用模型 | 规划、编辑、评价、压缩、命名各有预算与模型 | 成本可控；交接损失、同错、额外请求、评价模型不天然独立可靠 | AI-S03、A-D08、GO-S06 |

传输 fallback（C-S12）不等同于模型 fallback。不要仅凭低价选择模型；评估单位是验收合格的任务，而不是单 token。路由错误造成重复工作时，便宜模型可能更贵。

## 建议契约（I）

ModelSpec = provider/endpoint/trust-domain + protocol + resolved model/version + modalities + tool semantics + context/output window + reasoning options + pricing source + rate limits + credential reference（不存原始密钥）。区分 catalog capability、实测能力与暂时 availability。未知能力失败关闭或在无副作用环境探测。

每个 attempt 记录 chosen_model、reason、parent task/step、配置/上下文版本、transport、usage（含 cached/read/write/reasoning）、实际/估计费用来源、失败类、是否有已执行工具；切换模型前重算 token/media/tool 投影并判断旧签名/response ID 能否沿用。不要为了恢复流而重放外部动作。请求路由还须服从数据驻留、用户授权与 [P08](authorization-and-isolation.md)。

组合选型：单模型先跑通验收，让适配器接口可插拔；待真实错误/成本数据出现后添加健康 fallback；只有跨任务差异足够大才加分类路由。测试矩阵：结构化消息、跨模型历史、空缺结束事件、取消、流截断、tool calls、缓存与账单对照。没有真实模型/API 对照实验，不提供供应商性能排名。资源控制见 [P13](resource-and-scheduling.md)。
