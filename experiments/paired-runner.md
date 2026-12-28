# 配对实验执行器：单次生成、盲重试与独立验收

V0.3-alpha 新增可运行实验入口（Python 标准库）。以 10 个合成记录抽取任务、3 个配置进行配对试跑，固定模型策略和任务，随机化顺序。目标不是做通用排行榜，而是将[真实模型实验协议](real-model-protocol.md)的最小一部分转化为可运行程序。

```bash
python3 experiments/paired_runner.py
python3 -m unittest discover -s experiments -p 'test_paired_runner.py' -v
```

## 本地实测（脚本模式，非真实 LLM）

| 配置 | 客观合格 | 错误接受 | 调用次数 |
|---|---:|---:|---:|
| 单次生成 | 0/10 | 10 | 10 |
| 盲重试（两次） | 0/10 | 10 | 20 |
| 独立验收与反馈（最多两次） | 10/10 | 0 | 20 |

5/5 单元测试通过（Python 3.12.16）。**该结果由故意构造的脚本策略决定，不能用来宣称真实模型提升 100%**。它只验证流水线可区分错误交付、调用预算和独立判据。真实模型实验需要固定任务与模型版本，核验 provider 返回的用量、失败和账单。

## 实际模型接入（尚未运行）

使用自己明确授权的兼容 Chat Completions endpoint，填入环境变量 HARNESS_BASE_URL（包含服务定义的 API 路径，如 /v1，但不带 /chat/completions）、HARNESS_MODEL、HARNESS_API_KEY。不将密钥写入命令历史、代码或提交。服务可能产生实际费用；默认不访问网络，显式执行开关才发送请求。

```bash
python3 experiments/paired_runner.py --execute --max-requests 50 --output /tmp/harness-run.json
```

首轮最多 50 次请求，每次最多 256 输出 token（由提供商执行限制，输入/推理 token 和美元成本不保证）。无自动重试、拒绝重定向，失败记录为错误类型。单次与两次配置的调用上限不同；盲重试与独立验收同为最多两次，主要比较后两者。当前只支持文本 JSON 抽取，没有运行真正的 coding agent、上下文长任务、多模态、tool calling、供应商真实预算和真实账单验证。日志保存哈希与用量，不保存模型原文，因此若要分析具体失败，需要在授权环境增加脱敏轨迹记录；不要自动提交实际运行日志。

源代码：[paired_runner.py](paired_runner.py)；测试：[test_paired_runner.py](test_paired_runner.py)。
