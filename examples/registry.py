"""List the tasks the pinned harness exposes (official CLI, no weights)."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "lm_eval", "--tasks", "list"],
    check=True,
    capture_output=True,
    text=True,
)
print(result.stdout.splitlines()[:5])
