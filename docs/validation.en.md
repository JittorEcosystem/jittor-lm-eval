# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Verified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / NVIDIA / CUDA**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`
- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`

**Official suites / Ascend**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`

<a id="lm-eval-overview"></a>

## Evaluation overview

Upstream example: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| NVIDIA / CUDA | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |

<a id="transformer-lens"></a>

## TransformerLens integration

Upstream example: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| NVIDIA / CUDA | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |

<a id="visualize-wandb"></a>

## WandB visualisation

Upstream example: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| NVIDIA / CUDA | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |

<a id="visualize-zeno"></a>

## Zeno visualisation

Upstream example: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| NVIDIA / CUDA | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official smoke needs HuggingFace model weights and datasets; huggingface.co is unreachable from this host (Errno 101), so only the 2 offline tests execute |
