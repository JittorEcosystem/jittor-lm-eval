# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Verified |
| NVIDIA / CUDA | Verified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / CPU**

- `evaluator`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware AMD EPYC 7763 64-Core Processor (probe); commit `d6de81643928`

**Official suites / NVIDIA / CUDA**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`
- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`

**Official suites / Ascend**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`
- `evaluator`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`

<a id="lm-eval-overview"></a>

## Evaluation overview

Upstream example: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | The complete CPU evaluator suite passed on the locked framework. The overview notebook's CPU workflow is untested. |
| NVIDIA / CUDA | Verified | The Overview notebook ran all six CLI calls on an RTX 4090 with pinned Jittor, the same Pythia-2.8B snapshot and original tasks, each with the original limit of 10. The undefined process_docs variable was corrected, and the Colab sample viewer used a local read. All six child processes verified Jittor ownership and CUDA execution with zero fallback. |

Evidence: `example:lm-eval-overview:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: every evaluation cell hardcodes EleutherAI/pythia-2.8b (~5.6 GB) and invokes !pip/!lm_eval through Colab and accelerate, ending with a google.colab.files cell; the checkpoint is not downloaded here and those external cells cannot run. |

<a id="transformer-lens"></a>

## TransformerLens integration

Upstream example: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | On the locked CPU framework, the stock example tokenized 9,501 requests and stopped on the first scoring call because the returned tensor lacked logits. Native PyTorch evaluated all 2,376 ARC-Easy questions. |
| NVIDIA / CUDA | Verified | The unchanged upstream TransformerLens example ran Pythia-70m on one RTX 4090 and completed the full ARC-Easy test split. It evaluated 2,376 questions and 9,501 candidate answers. The model device was CUDA with 38.97% accuracy and zero backend fallback attempts. |

Evidence: `example:transformer-lens:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Verified | official examples/transformer-lens.py: pythia-70m + arc_easy ran to completion (acc 0.3897, acc_norm 0.3594) with transformer_lens 3.9 (transformers 5.9) and the environment's lm_eval HFLM getattr(out, 'logits', out) fallback for the example's Python-side adapter attribute |

Evidence: `example:transformer-lens:ascend` in `support/results.json` (written by `python tools/run_upstream_tests.py`).

<a id="visualize-wandb"></a>

## WandB visualisation

Upstream example: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | The W&B notebook's CPU workflow is untested. The CPU evaluator suite passed separately. |
| NVIDIA / CUDA | Verified | The Phi-2 notebook completed the CLI sample and the full Python evaluation on the pinned Jittor version and an RTX 4090. It used the current task-list and init_args API with offline W&B. All 10,042 HellaSwag and 100 MMLU abstract algebra samples were saved, with 55.85% and 31.0% accuracy. The W&B HellaSwag table contains 10,000 rows and the complete sample data is stored separately. Backend fallback was zero. |

Evidence: `example:visualize-wandb:cuda` in `support/results.json` (written by `python tools/run_upstream_tests.py`).
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the notebook reads online runs through wandb.Api() and needs a W&B account/API key, which this host does not have. |

<a id="visualize-zeno"></a>

## Zeno visualisation

Upstream example: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The stock notebook requires credentials for a Zeno project to upload and read results. |
| NVIDIA / CUDA | Blocked | Locked framework f0e862552 evaluated 10 stock samples each for HellaSwag and WikiText on one RTX 4090 with official GPT-Neo-2.7B weights, BF16, batch size 2, and zero CUDA fallback attempts. The native control used the same batch size and samples. Both measured HellaSwag accuracy of 0.4. Length-normalized accuracy was 0.4 on Jittor and 0.3 on native PyTorch, and WikiText word perplexity was 14.598 and 14.729 respectively. Batch size 8 exceeded GPU memory on the lock. Jittor 10ba0dd82 completed batch size 8. Both runtimes measured HellaSwag accuracy 0.4 and length-normalized accuracy 0.3. Word perplexity was 14.731 on Jittor and 14.729 on native PyTorch. The stock exporter missed the nested result directory and misread multiple-choice options. The exporter candidate passed three offline regressions. The stock CLI read the real HellaSwag and WikiText artifacts from a relative nested path and assembled ten dataset and system rows for each task, with matching IDs and all HellaSwag choices present. Cloud upload requires Zeno credentials. Jobs 195981, 195982, 195995, 196015, and 196019. [Validation record](https://github.com/JittorEcosystem/jittor-lm-eval/pull/22#issuecomment-7050548270) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: the notebook needs a Zeno account and an online project (zeno_client upload/read); this host has no such credentials. |
