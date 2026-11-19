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

<a id="lm-eval-overview"></a>

## 评测总览

上游示例: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| NVIDIA / CUDA | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |

<a id="transformer-lens"></a>

## TransformerLens 集成

上游示例: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| NVIDIA / CUDA | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |

<a id="visualize-wandb"></a>

## WandB 可视化

上游示例: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| NVIDIA / CUDA | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |

<a id="visualize-zeno"></a>

## Zeno 可视化

上游示例: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| NVIDIA / CUDA | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 smoke 依赖 HuggingFace 的模型权重与数据集；本机到 huggingface.co 网络不可达（Errno 101），只有 2 个离线用例可执行 |
