# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测在前，上游示例按任务顺序列出。点击设备状态查看验证范围、运行记录或阻塞原因。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | [未验证](validation.md#unit-tests) | [已验证](validation.md#unit-tests)<br>59 个选定测试节点 | [未验证](validation.md#unit-tests) | [已验证](validation.md#unit-tests)<br>59 个选定测试节点 |
| [评测总览](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/lm-eval-overview.ipynb) | [阻塞](validation.md#lm-eval-overview) | [部分验证](validation.md#lm-eval-overview)<br>1 条运行记录 | [不适用](validation.md#lm-eval-overview) | [阻塞](validation.md#lm-eval-overview) |
| [TransformerLens 集成](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/transformer-lens.py) | [阻塞](validation.md#transformer-lens) | [已验证](validation.md#transformer-lens)<br>1 条运行记录 | [不适用](validation.md#transformer-lens) | [已验证](validation.md#transformer-lens)<br>1 条运行记录 |
| [WandB 可视化](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-wandb.ipynb) | [阻塞](validation.md#visualize-wandb) | [阻塞](validation.md#visualize-wandb) | [不适用](validation.md#visualize-wandb) | [阻塞](validation.md#visualize-wandb) |
| [Zeno 可视化](https://github.com/EleutherAI/lm-evaluation-harness/blob/d6de81643928d653435c431bae19945d41d32520/examples/visualize-zeno.ipynb) | [阻塞](validation.md#visualize-zeno) | [阻塞](validation.md#visualize-zeno) | [不适用](validation.md#visualize-zeno) | [阻塞](validation.md#visualize-zeno) |
