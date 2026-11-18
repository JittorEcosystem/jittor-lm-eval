# Upstream guide

Upstream: https://github.com/EleutherAI/lm-evaluation-harness @ `d6de81643928d653435c431bae19945d41d32520` (v0.4.13).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.
