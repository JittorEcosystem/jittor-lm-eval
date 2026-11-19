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
| Ascend | 部分验证 |

**官方套件 / NVIDIA / CUDA**

- `registry`：采集 51、通过 51、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090；commit `d6de81643928`
- `smoke`：采集 8、通过 8、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090；commit `d6de81643928`

**官方套件 / Ascend**

- `registry`：采集 51、通过 51、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `d6de81643928`
- `evaluator`：采集 4、通过 1、失败 3、跳过 0；硬件 Ascend 910B3 (probe)；commit `d6de81643928`
  失败节点：upstream.snapshot.tests.test_evaluator::test_printed_results[['mmlu_stem']-10-hf-pretrained=EleutherAI/pythia-14m-deduped,dtype=float32,device=cpu], upstream.snapshot.tests.test_evaluator::test_printed_results[['lambada_openai']-10-hf-pretrained=EleutherAI/pythia-14m-deduped,dtype=float32,device=cpu], upstream.snapshot.tests.test_evaluator::test_printed_results[['wikitext']-10-hf-pretrained=EleutherAI/pythia-14m-deduped,dtype=float32,device=cpu]

<a id="lm-eval-overview"></a>

## 评测总览

上游示例: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：概览 notebook 以 EleutherAI/pythia-2.8b 运行 MMLU 演示任务，并包含 Colab 专用单元（google.colab.files）；本环境未下载该权重，未执行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |

<a id="transformer-lens"></a>

## TransformerLens 集成

上游示例: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：官方示例 import transformer_lens.HookedTransformer；TransformerLens 4.x 已移除该类，2.16.1 又依赖旧版 transformers（访问 GPTNeoXConfig.rotary_pct，transformers 4.56 已移除）。该示例的依赖区间与 lm-eval 0.4.13 所需版本冲突，属上游版本问题。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |

<a id="visualize-wandb"></a>

## WandB 可视化

上游示例: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：示例先调用 wandb.login()，需要 Weights & Biases 账号/网络；随后用 phi-2（trust_remote_code）跑 hellaswag/mmlu。离线环境无凭据，未执行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |

<a id="visualize-zeno"></a>

## Zeno 可视化

上游示例: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：示例设置 ZENO_API_KEY 并调用 scripts/zeno_visualize.py 上传结果，需要 Zeno 云服务凭据；本环境没有，未执行。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 示例任务尚未运行；evaluator 的 golden 对比暴露了 Jittor 侧模型数值差异（同 CPU/prompt 下 logprob −6.13 对 native torch −4.77），已在验证页登记为 finding |
