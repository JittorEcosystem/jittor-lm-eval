# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details.

This integration pins [lm_eval v0.4.13](https://github.com/EleutherAI/lm-evaluation-harness/tree/d6de81643928d653435c431bae19945d41d32520) and [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d).

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Item | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Upstream unit tests](testing.en.md) | [Passed](validation.en.md#unit-tests)<br>8 selected test nodes | [Passed](validation.en.md#unit-tests)<br>59 selected test nodes | [Unverified](validation.en.md#unit-tests) | [Passed](validation.en.md#unit-tests)<br>59 selected test nodes |
| [TransformerLens integration](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py) | [Blocked](validation.en.md#transformer-lens) | [Passed](validation.en.md#transformer-lens)<br>Official example run | [Not applicable](validation.en.md#transformer-lens) | [Passed](validation.en.md#transformer-lens)<br>Official example run |
| [WandB visualisation](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb) | [Unverified](validation.en.md#visualize-wandb) | [Passed](validation.en.md#visualize-wandb)<br>Official example run | [Not applicable](validation.en.md#visualize-wandb) | [Blocked](validation.en.md#visualize-wandb) |
| [Evaluation overview](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb) | [Unverified](validation.en.md#lm-eval-overview) | [Partially verified](validation.en.md#lm-eval-overview)<br>Selected test run | [Not applicable](validation.en.md#lm-eval-overview) | [Blocked](validation.en.md#lm-eval-overview) |
| [Zeno visualisation](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb) | [Blocked](validation.en.md#visualize-zeno) | [Blocked](validation.en.md#visualize-zeno) | [Not applicable](validation.en.md#visualize-zeno) | [Blocked](validation.en.md#visualize-zeno) |

Passed applies to the recorded scope. Partially verified indicates incomplete coverage. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.
