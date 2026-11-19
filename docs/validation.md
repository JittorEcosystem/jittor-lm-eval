# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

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

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 已验证 | official suite examples/lm-eval-overview.ipynb |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：notebook 的每个评测单元都硬编码 EleutherAI/pythia-2.8b（约 5.6 GB）并通过 !pip/!lm_eval 调用 Colab 与 accelerate，最后还有 google.colab.files 单元；本机未下载该 checkpoint，且这些外部单元无法执行。 |

证据：`support/results.json` 的 `lm-eval-overview:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="transformer-lens"></a>

## TransformerLens 集成

上游示例: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 已验证 | official suite examples/transformer-lens.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 已验证 | official examples/transformer-lens.py: pythia-70m + arc_easy ran to completion (acc 0.3897, acc_norm 0.3594) with transformer_lens 3.9 (transformers 5.9) and the environment's lm_eval HFLM getattr(out, 'logits', out) fallback for the example's Python-side adapter attribute |

证据：`support/results.json` 的 `transformer-lens:cuda`（`python tools/run_upstream_tests.py` 生成）。

证据：`support/results.json` 的 `example:transformer-lens:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="visualize-wandb"></a>

## WandB 可视化

上游示例: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测（WANDB_MODE=offline）：CLI 单元 exit 0（phi-2 trust_remote_code，hellaswag acc 0.4 / mmlu_abstract_algebra acc 0.6，limit 10，wandb 离线记录）。但最后一个单元把逗号串直接传给 Python API：`lm_eval.simple_evaluate(tasks="hellaswag,mmlu_abstract_algebra")`，lm_eval 0.4.13 只接受任务名列表，报 KeyError: Spec 'hellaswag,mmlu_abstract_algebra' is not a registered task/group/tag name；逗号拆分只在 CLI 层。因此笔记本在本 pin 上无法不改动地跑完（笔记本与 API 版本漂移），未计为已验证。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：notebook 通过 wandb.Api() 读取在线 run 并需要 W&B 账号/API key，本机无此凭据。 |

<a id="visualize-zeno"></a>

## Zeno 可视化

上游示例: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：示例设置 ZENO_API_KEY 并调用 scripts/zeno_visualize.py 上传结果，需要 Zeno 云服务凭据；本环境没有，未执行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：notebook 需要 Zeno 账号与在线项目（zeno_client 上传/读取），本机无此凭据。 |
