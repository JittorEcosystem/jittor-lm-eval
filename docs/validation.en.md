# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Passed |
| AMD / ROCm | Unverified |
| Ascend | Passed |

**Official suites / NVIDIA / CUDA**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`
- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090; commit `d6de81643928`

**Official suites / Ascend**

- `registry`: 51 collected, 51 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`
- `evaluator`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `d6de81643928`

<a id="transformer-lens"></a>

## TransformerLens integration

Upstream example: [`examples/transformer-lens.py`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Passed | official suite examples/transformer-lens.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | official examples/transformer-lens.py: pythia-70m + arc_easy ran to completion (acc 0.3897, acc_norm 0.3594) with transformer_lens 3.9 (transformers 5.9) and the environment's lm_eval HFLM getattr(out, 'logits', out) fallback for the example's Python-side adapter attribute |

See `transformer-lens:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:transformer-lens:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lm-eval-overview"></a>

## Evaluation overview

Upstream example: [`examples/lm-eval-overview.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Partially verified | The RTX 4090 run covered BoolQ, CoLA, MMLU geography, continuation and function-prompt evaluation. The run omitted the Colab results viewer and the final process_docs example, which references undefined doc and out_doc names. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On one Ascend 910B3, framework candidate ec3a986547e03c6508aba7b05da9ba6a8b93fa3c used the notebook's original task configurations and specified Pythia-2.8B checkpoint (revision 2a259cdd96a4beb1cdf467512e3904197345f6a9) to complete BoolQ, MMLU geography, continuation, and function-prompt evaluation. The local CLI runs covered 10 samples per task and 140 loglikelihood requests in total with zero CPU fallback. The dataset loader rejected the original glue identifier. Using the fully qualified ID nyu-mll/glue completed CoLA on 10 samples with 20 scoring requests and zero CPU fallback. The final process_docs cell references undefined doc and out_doc names. Correcting those two references in the local copy completed 10 samples and 40 scoring requests with zero CPU fallback. The Colab viewer was not exercised. |

See `lm-eval-overview:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="visualize-wandb"></a>

## WandB visualisation

Upstream example: [`examples/visualize-wandb.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090 (WANDB_MODE=offline): the CLI cell exits 0 (phi-2 trust_remote_code, hellaswag acc 0.4 / mmlu_abstract_algebra acc 0.6, limit 10, logged to W&B offline). The final cell passes a comma string to the Python API, `lm_eval.simple_evaluate(tasks="hellaswag,mmlu_abstract_algebra")`; lm_eval 0.4.13 accepts only a task-name list and raises KeyError: Spec 'hellaswag,mmlu_abstract_algebra' is not a registered task/group/tag name. Comma splitting exists only in the CLI, so the notebook cannot finish unmodified at this pin (notebook/API version drift); it is not counted as verified. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The pinned lm-eval and Jittor versions on the Ascend host reproduced KeyError when the notebook's final tasks argument was passed to TaskManager. The comma-separated string was treated as a single task name. With a task-name list, Jittor candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf ran 40 loglikelihood requests for 10 mmlu_abstract_algebra samples on one Ascend 910B3, saved per-sample results, and returned accuracy 0.20. This run used local Pythia-2.8B weights in place of Phi-2 and covered only abstract algebra. HellaSwag data requests timed out. Replaying the saved results reproduced a second notebook error. Passing project and job_type directly to WandbLogger raises TypeError at this pin. Passing them through init_args completed offline logging with W&B 0.16.6 in a local test environment that restored two NumPy 2 type aliases and skipped initialization of the unused printer. The saved metric table reported accuracy 0.20, the sample table contained 10 rows, and two JSON artifacts were staged locally. A later run read the official HellaSwag data from local Parquet files and evaluated both notebook tasks on the same candidate with Pythia-2.8B, using 10 samples per task. HellaSwag accuracy was 0.40 and normalized accuracy was 0.30. The same local logger configuration saved offline tables for both tasks. Native torch_npu used the same checkpoint, FP16, and matching prompts. It selected the same answers for all 10 samples in each task and matched the accuracies. The maximum absolute choice loglikelihood differences were 0.158 for HellaSwag and 0.0451 for MMLU. A follow-up used the notebook's Phi-2 checkpoint (revision 810d367871c1d460086d9f82db8696f2e0a0fcd0, both shards verified by SHA-256) with FP16 on one Ascend 910B3 and the same candidate. With a task-name list, it ran 10 samples per task and 80 loglikelihood requests. HellaSwag accuracy was 0.40 and normalized accuracy was 0.30. MMLU abstract algebra accuracy was 0.60. Native torch_npu matched all predicted choices with the same weights, precision and prompts. The local W&B run saved both sample tables and aggregate metrics. The default rerun on the pinned framework was stopped after over four minutes in CPU random initialization. Using Transformers no_init_weights to bypass that step, the pinned framework loaded 453 weight tensors and failed on the first evaluation forward because ACL matrix multiplication received float32 activations and float16 weights. Online upload remains unverified. |

<a id="visualize-zeno"></a>

## Zeno visualisation

Upstream example: [`examples/visualize-zeno.ipynb`](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | the example tasks have not been run; the evaluator golden comparison exposes a Jittor-side model-numeric difference (logprob -6.13 vs native torch -4.77 on the same CPU prompt), recorded as a finding on the validation page |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the example sets ZENO_API_KEY and calls scripts/zeno_visualize.py to upload results to the Zeno cloud; no credentials exist here, so it was not run. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official notebook specifies --device mps. A minimal tensor allocation on the pinned Jittor Ascend runtime reproduced the unsupported MPS placement error. Candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf ran HellaSwag and WikiText on one Ascend 910B3 using Pythia-2.8B in place of GPT-Neo 2.7B and official data read from local Parquet files. Each task evaluated 10 samples. HellaSwag accuracy was 0.40 and WikiText word perplexity was 13.4475. Native torch_npu with the same checkpoint, FP16, and matching prompts selected the same HellaSwag answers and matched the accuracy. Its WikiText word perplexity was 13.4489. The pinned conversion functions read evaluator-exported JSONL, but the HellaSwag converter wrote characters from argument keys as choices for all 10 records. A local copy reading choice text from arg_1 matched the original choices on all 10 records. Dataset and model-output tables were generated locally for both tasks. Online upload requires Zeno API credentials and a target project. |
