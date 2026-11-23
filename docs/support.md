# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

先列出上游单测，再列出官方任务。有通过记录的任务排在前面，其次是部分验证的任务。任务名链接到固定提交的上游示例，设备状态链接到验证记录。

当前集成固定使用 [lm_eval v0.4.13](https://github.com/EleutherAI/lm-evaluation-harness/tree/d6de81643928d653435c431bae19945d41d32520) 和 [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d)。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 项目 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [上游单测](testing.md) | [通过](validation.md#unit-tests)<br>8 个选定测试节点 | [通过](validation.md#unit-tests)<br>59 个选定测试节点 | [未验证](validation.md#unit-tests) | [通过](validation.md#unit-tests)<br>59 个选定测试节点 |
| [TransformerLens 集成](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py) | [阻塞](validation.md#transformer-lens) | [通过](validation.md#transformer-lens)<br>官方示例记录 | [不适用](validation.md#transformer-lens) | [通过](validation.md#transformer-lens)<br>官方示例记录 |
| [WandB 可视化](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb) | [未验证](validation.md#visualize-wandb) | [通过](validation.md#visualize-wandb)<br>官方示例记录 | [不适用](validation.md#visualize-wandb) | [阻塞](validation.md#visualize-wandb) |
| [评测总览](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb) | [未验证](validation.md#lm-eval-overview) | [部分验证](validation.md#lm-eval-overview)<br>选定测试记录 | [不适用](validation.md#lm-eval-overview) | [阻塞](validation.md#lm-eval-overview) |
| [Zeno 可视化](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb) | [阻塞](validation.md#visualize-zeno) | [阻塞](validation.md#visualize-zeno) | [不适用](validation.md#visualize-zeno) | [阻塞](validation.md#visualize-zeno) |

通过指记录中的选定范围已通过。部分验证表示只覆盖了部分范围。阻塞表示当前条件下无法完成验收。未验证表示尚无验收结论。不适用表示该项不在此设备的验收范围内。
