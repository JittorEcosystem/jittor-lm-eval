"""本仓最小接入示例：调用 lm-eval 官方 CLI 列出任务。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
"""
import subprocess
import sys

result = subprocess.run([sys.executable, "-m", "lm_eval", "--tasks", "list"],
                        check=True, capture_output=True, text=True)
print(result.stdout.splitlines()[:5])
