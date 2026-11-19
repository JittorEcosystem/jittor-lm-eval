# Quickstart

1. Install Jittor `2.0.2` (`f0e8625527aa39b62280ba936ada1c791ac2158d`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Check out upstream `https://github.com/EleutherAI/lm-evaluation-harness` at the pinned commit `d6de81643928d653435c431bae19945d41d32520`;
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: A public benchmark suite is the only hard evidence that accuracy did not regress, and the most convincing material against torch_npu.

This checkout has not been validated on a device; commands follow the upstream
documentation.
