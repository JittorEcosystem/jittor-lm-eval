# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 已验证 |
| AMD / ROCm | 未验证 |
| Ascend | 已验证 |

**官方套件 / NVIDIA / CUDA**

- `registry`：采集 51、通过 51、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090；commit `d6de81643928`
- `smoke`：采集 8、通过 8、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090；commit `d6de81643928`

**官方套件 / Ascend**

- `registry`：采集 51、通过 51、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d6de81643928`
- `evaluator`：采集 8、通过 8、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d6de81643928`

<a id="lm-eval-overview"></a>

## 评测总览

上游示例: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 已验证 | 固定 Jittor 版本在 RTX 4090 上运行 Overview 的六个原 CLI 命令，使用同一 Pythia-2.8B 权重和原任务，每项按原限制评估 10 条。修正教程 process_docs 未定义变量，Colab 样本查看改为本地读取。六个子进程均验证 Jittor 前端和实际 CUDA 执行，回退 0 次。 |

证据：`support/results.json` 的 `example:lm-eval-overview:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：notebook 的每个评测单元都硬编码 EleutherAI/pythia-2.8b（约 5.6 GB）并通过 !pip/!lm_eval 调用 Colab 与 accelerate，最后还有 google.colab.files 单元；本机未下载该 checkpoint，且这些外部单元无法执行。 |

<a id="transformer-lens"></a>

## TransformerLens 集成

上游示例: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 已验证 | 单张 RTX 4090 执行未修改的上游 TransformerLens 示例。Pythia-70m 完成 ARC-Easy 测试集全部 2,376 道题及 9,501 次候选答案评分。模型设备为 CUDA，准确率 38.97%，后端回退 0 次。 |

证据：`support/results.json` 的 `example:transformer-lens:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official examples/transformer-lens.py: pythia-70m + arc_easy ran to completion (acc 0.3897, acc_norm 0.3594) with transformer_lens 3.9 (transformers 5.9) and the environment's lm_eval HFLM getattr(out, 'logits', out) fallback for the example's Python-side adapter attribute |

证据：`support/results.json` 的 `example:transformer-lens:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="visualize-wandb"></a>

## WandB 可视化

上游示例: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 已验证 | 原 Phi-2 notebook 在固定 Jittor 版本、RTX 4090 上完成 CLI 小样本和 Python 全量评估。使用当前 API 的任务列表与 init_args，W&B 离线运行。Python 结果完整保存 HellaSwag 10,042 条、MMLU abstract algebra 100 条，准确率分别 55.85% 和 31.0%。W&B 表保留 HellaSwag 10,000 行，完整样本另存，回退 0 次。 |

证据：`support/results.json` 的 `example:visualize-wandb:cuda`（`python tools/run_upstream_tests.py` 生成）。
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：notebook 通过 wandb.Api() 读取在线 run 并需要 W&B 账号/API key，本机无此凭据。 |

<a id="visualize-zeno"></a>

## Zeno 可视化

上游示例: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：示例设置 ZENO_API_KEY 并调用 scripts/zeno_visualize.py 上传结果，需要 Zeno 云服务凭据；本环境没有，未执行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：notebook 需要 Zeno 账号与在线项目（zeno_client 上传/读取），本机无此凭据。 |
