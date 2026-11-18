# Upstream guide

Upstream: https://github.com/EleutherAI/lm-evaluation-harness @ `d6de81643928d653435c431bae19945d41d32520` (v0.4.13).

- The official examples and tests live in the upstream checkout and are run the upstream
  way; this repository copies no example code;
- `upstream/lock.json` fixes the source and records the example inventory (path, kind
  and entry point); `support/tasks.json` is the task view of that inventory;
- `support/upstream-suites.json` records runnable test selections (currently empty — no
  run has been registered);
- Failures are recorded as upstream defects here, never worked around.
