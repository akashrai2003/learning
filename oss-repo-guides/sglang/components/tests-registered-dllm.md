# Registered tests: dllm

**Scope:** test/registered/dllm · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/dllm/test_dllm_batching_fdfo.py :L23-L47](../../../../OSS/sglang/test/registered/dllm/test_dllm_batching_fdfo.py#L23-L47) | .py | defines: TestBatchingFDFO |
| [test/registered/dllm/test_dllm_fdfo_joint_threshold.py :L25-L49](../../../../OSS/sglang/test/registered/dllm/test_dllm_fdfo_joint_threshold.py#L25-L49) | .py | defines: TestBatchingFDFOJointThreshold |
| [test/registered/dllm/test_llada2_mini_amd.py :L26-L50](../../../../OSS/sglang/test/registered/dllm/test_llada2_mini_amd.py#L26-L50) | .py | doc: Test LLaDA2 (Diffusion Language Model) on AMD GPUs. defines: TestLLaDA2MiniAMD |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
