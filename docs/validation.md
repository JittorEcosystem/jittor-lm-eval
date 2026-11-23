# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 通过 |
| NVIDIA / CUDA | 通过 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / CPU**

- `evaluator`：采集 8、通过 8、失败 0、跳过 0；硬件 AMD EPYC 7763 64-Core Processor (probe)；commit `d6de81643928`

**官方套件 / NVIDIA / CUDA**

- `registry`：采集 51、通过 51、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090；commit `d6de81643928`
- `smoke`：采集 8、通过 8、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090；commit `d6de81643928`

**官方套件 / Ascend**

- `registry`：采集 51、通过 51、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d6de81643928`
- `evaluator`：采集 8、通过 8、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d6de81643928`

<a id="transformer-lens"></a>

## TransformerLens 集成

上游示例: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 锁定框架下的原版 CPU 示例完成 9,501 个请求的分词，首次评分因返回张量缺少 logits 停止。原生 PyTorch 完成全部 2,376 道 ARC-Easy 题。 |
| NVIDIA / CUDA | 通过 | 单张 RTX 4090 执行未修改的上游 TransformerLens 示例。Pythia-70m 完成 ARC-Easy 测试集全部 2,376 道题及 9,501 次候选答案评分。模型设备为 CUDA，准确率 38.97%，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | official examples/transformer-lens.py: pythia-70m + arc_easy ran to completion (acc 0.3897, acc_norm 0.3594) with transformer_lens 3.9 (transformers 5.9) and the environment's lm_eval HFLM getattr(out, 'logits', out) fallback for the example's Python-side adapter attribute |

运行记录见 [support/results.json](../support/results.json) 中的 `example:transformer-lens:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:transformer-lens:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="visualize-wandb"></a>

## WandB 可视化

上游示例: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 原版 W&B notebook 的 CPU 工作流尚未执行，CPU evaluator 套件已单独通过。 |
| NVIDIA / CUDA | 通过 | 原 Phi-2 notebook 在固定 Jittor 版本、RTX 4090 上完成 CLI 小样本和 Python 全量评估。使用当前 API 的任务列表与 init_args，W&B 离线运行。Python 结果完整保存 HellaSwag 10,042 条、MMLU abstract algebra 100 条，准确率分别 55.85% 和 31.0%。W&B 表保留 HellaSwag 10,000 行，完整样本另存，回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 lm-eval 和 Jittor 版本的 Ascend 环境中，将 notebook 最后一格的原始 tasks 参数交给 TaskManager 复现了 KeyError。逗号串被当成单个任务名。改用任务名列表后，候选框架 4952e8ee2e43d18ebe8201e2322e5fe754622baf 在单张 Ascend 910B3 上使用本地 Pythia-2.8B 权重，对 mmlu_abstract_algebra 的 10 条样本完成了 40 次 loglikelihood 请求，保存了逐样本结果，准确率为 0.20。此次运行替换了原示例的 Phi-2，且只执行了代数任务。HellaSwag 数据请求超时。后续用保存的结果实测发现，原 notebook 直接传 project 和 job_type 会触发 TypeError，固定版本的 WandbLogger 通过 init_args 接收这些参数。改用该签名后，W&B 0.16.6 在为 NumPy 2 补两处旧类型别名并跳过未使用的打印器初始化的本地验证环境中完成离线写入。核对了准确率 0.20、10 行逐样本表和两个本地 JSON 产物。后续从本地 Parquet 读取官方 HellaSwag 数据，使用同一候选和 Pythia-2.8B 完成 notebook 的两项评测，各取 10 条样本。HellaSwag 准确率为 0.40，归一化准确率为 0.30。用同样的本地 logger 配置写出了两项任务的离线表。原生 torch_npu 对照使用同一权重、FP16 和相同提示，两项任务各 10 条样本均得到相同的答案选项及准确率。HellaSwag 和 MMLU 的选项 loglikelihood 最大绝对差分别为 0.158 和 0.0451。后续用原示例的 Phi-2 权重（修订 810d367871c1d460086d9f82db8696f2e0a0fcd0，两个分片均通过 SHA-256 校验）在同一候选框架和单张 Ascend 910B3 上执行 FP16 评测。任务名改用列表，每项各 10 条样本，共 80 次 loglikelihood 请求。HellaSwag 准确率 0.40，归一化准确率 0.30，MMLU 抽象代数准确率 0.60。原生 torch_npu 使用相同权重、精度和提示，两项的全部预测选项一致。Jittor 的两项逐样本表和汇总指标均写入本地 W&B 离线运行。固定框架的默认复跑在 CPU 随机初始化阶段持续运行超过四分钟后手动终止。使用 Transformers 的 no_init_weights 跳过该阶段后，固定框架加载了 453 个权重张量，首次评测前向因 ACL 矩阵乘的 float32 激活与 float16 权重类型不匹配而退出。在线上传尚待验证。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:visualize-wandb:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lm-eval-overview"></a>

## 评测总览

上游示例: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 锁定框架已通过完整 CPU evaluator 套件，原版总览 notebook 的 CPU 工作流尚未执行。 |
| NVIDIA / CUDA | 部分验证 | RTX 4090 的记录覆盖 BoolQ、CoLA、MMLU 地理、续写和函数提示五项评测。运行跳过 Colab 结果查看器以及引用未定义 doc / out_doc 的最后一个 process_docs 示例。 另一次同锁定版本的 CUDA 复验完成六条原 CLI 命令，每项使用原限额 10 条，回退 0 次。该复验补齐 process_docs 的示例变量，并从本地读取样本。记录见 [example:lm-eval-overview:cuda](../support/results.json)。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在单张 Ascend 910B3 上，框架候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 使用 notebook 的原始任务配置和指定的 Pythia-2.8B 权重（版本 2a259cdd96a4beb1cdf467512e3904197345f6a9），完成 BoolQ、MMLU 地理、续写和函数提示四项评测。每项使用 10 条样本，共 140 次 loglikelihood 请求，CPU 回退为零。运行使用本地命令行。CoLA 原配置的 glue ID 被数据加载器拒绝，改用同一数据集的完整 ID nyu-mll/glue 后完成 10 条样本和 20 次评分请求，CPU 回退为零。最后的 process_docs 单元引用未定义的 doc 和 out_doc，临时修正这两处变量引用后完成 10 条样本和 40 次评分请求，CPU 回退为零。Colab 结果查看器未运行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `lm-eval-overview:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="visualize-zeno"></a>

## Zeno 可视化

上游示例: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 原版 notebook 需要有权访问 Zeno 项目的凭据才能执行上传和读取结果。 |
| NVIDIA / CUDA | 阻塞 | 锁定框架 f0e862552 在单张 RTX 4090 上用官方 GPT-Neo-2.7B、BF16 和批大小 2 完成 HellaSwag、WikiText 各 10 条原版样本，CUDA 回退 0 次。原生对照使用同一批大小及样本。两侧 HellaSwag 准确率均为 0.4，长度归一化准确率分别为 0.4 和 0.3，WikiText 词困惑度分别为 14.598 和 14.729。批大小 8 在锁定框架上显存不足。Jittor 10ba0dd82 以批大小 8 完成，两侧 HellaSwag 的准确率和长度归一化准确率分别同为 0.4 和 0.3，词困惑度分别为 14.731 和 14.729。原版导出器找不到新布局下的结果目录，并误读多选题选项。导出器候选通过 3 项离线回归。用原版 CLI 从嵌套相对路径读取真实的 HellaSwag 和 WikiText 产物，分别生成 10 条数据及系统记录，两侧 ID 逐条对应，全部 HellaSwag 答案选项正确。云端上传仍需 Zeno 凭据。作业 195981、195982、195995、196015、196019。 [验证记录](https://github.com/JittorEcosystem/jittor-lm-eval/pull/22#issuecomment-7050548270) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 notebook 的评测命令指定 --device mps。在固定 Jittor 的 Ascend 环境中，最小张量分配复现了 MPS 放置不受支持的错误。候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 在单张 Ascend 910B3 上使用 Pythia-2.8B 替代 GPT-Neo 2.7B，并从本地 Parquet 读取官方数据。HellaSwag 和 WikiText 各完成 10 条样本评测，准确率为 0.40，词级困惑度为 13.4475。相同权重、FP16 和提示的原生 torch_npu 对照得到同样的 HellaSwag 选项和准确率，WikiText 词级困惑度为 13.4489。用固定脚本中的转换函数读取评测器导出的 JSONL 时，10 条 HellaSwag 记录均把字典键的字符写成选项。实验副本改从 arg_1 取选项文本后，10 条记录均与原始选项一致。两项任务的数据集表和模型输出表已在本地生成，在线上传需要 Zeno API 凭据和目标项目。 |
