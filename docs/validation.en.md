# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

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
- `evaluator`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`

<a id="lm-eval-overview"></a>

## Evaluation overview

Upstream example: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Verified | official suite examples/lm-eval-overview.ipynb |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: every evaluation cell hardcodes EleutherAI/pythia-2.8b (~5.6 GB) and invokes !pip/!lm_eval through Colab and accelerate, ending with a google.colab.files cell; the checkpoint is not downloaded here and those external cells cannot run. |

Evidence: `lm-eval-overview:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="transformer-lens"></a>

## TransformerLens integration

Upstream example: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Verified | official suite examples/transformer-lens.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official examples/transformer-lens.py: pythia-70m + arc_easy ran to completion (acc 0.3897, acc_norm 0.3594) with transformer_lens 3.9 (transformers 5.9) and the environment's lm_eval HFLM getattr(out, 'logits', out) fallback for the example's Python-side adapter attribute |

Evidence: `transformer-lens:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

Evidence: `example:transformer-lens:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="visualize-wandb"></a>

## WandB visualisation

Upstream example: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 (WANDB_MODE=offline): the CLI cell exits 0 (phi-2 trust_remote_code, hellaswag acc 0.4 / mmlu_abstract_algebra acc 0.6, limit 10, logged to W&B offline). The final cell passes a comma string to the Python API, `lm_eval.simple_evaluate(tasks="hellaswag,mmlu_abstract_algebra")`; lm_eval 0.4.13 accepts only a task-name list and raises KeyError: Spec 'hellaswag,mmlu_abstract_algebra' is not a registered task/group/tag name. Comma splitting exists only in the CLI, so the notebook cannot finish unmodified at this pin (notebook/API version drift); it is not counted as verified. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the notebook reads online runs through wandb.Api() and needs a W&B account/API key, which this host does not have. |

<a id="visualize-zeno"></a>

## Zeno visualisation

Upstream example: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the example sets ZENO_API_KEY and calls scripts/zeno_visualize.py to upload results to the Zeno cloud; no credentials exist here, so it was not run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the notebook needs a Zeno account and an online project (zeno_client upload/read); this host has no such credentials. |
