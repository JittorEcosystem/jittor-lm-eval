# Upstream source

- Repository: https://github.com/EleutherAI/lm-evaluation-harness
- Version: v0.4.13
- Commit: `d6de81643928d653435c431bae19945d41d32520`

No upstream snapshot is vendored in this repository: the official source, tests and
weights are fetched from upstream at the commit above. `upstream/lock.json` is the
machine-readable copy of that declaration; `support/upstream-suites.json` records the
runnable test selection (currently empty — no run has been registered). The source
check runs in `tools/upstream_inventory.py` and in the host contracts.
