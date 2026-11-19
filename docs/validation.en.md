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
| Ascend | Partially verified |

**Official suites / NVIDIA / CUDA**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`
- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`

**Official suites / Ascend**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`
- `evaluator`: 4 collected, 1 passed, 3 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`
  failing nodes: upstream.snapshot.tests.test_evaluator::test_printed_results[['mmlu_stem']-10-hf-pretrained=EleutherAI/pythia-14m-deduped,dtype=float32,device=cpu], upstream.snapshot.tests.test_evaluator::test_printed_results[['lambada_openai']-10-hf-pretrained=EleutherAI/pythia-14m-deduped,dtype=float32,device=cpu], upstream.snapshot.tests.test_evaluator::test_printed_results[['wikitext']-10-hf-pretrained=EleutherAI/pythia-14m-deduped,dtype=float32,device=cpu]

<a id="lm-eval-overview"></a>

## Evaluation overview

Upstream example: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |

<a id="transformer-lens"></a>

## TransformerLens integration

Upstream example: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |

<a id="visualize-wandb"></a>

## WandB visualisation

Upstream example: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |

<a id="visualize-zeno"></a>

## Zeno visualisation

Upstream example: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
