# Registered tests: sampling

**Scope:** test/registered/sampling · **Tracked files:** 6 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/sampling/test_deterministic_gumbel_u1.py :L22-L46](../../../../OSS/sglang/test/registered/sampling/test_deterministic_gumbel_u1.py#L22-L46) | .py | doc: The u == 1.0 gumbel bucket must neither go +inf (NaN -> samples vocab-masked defines: _sample, TestDeterministicGumbelU1 |
| [test/registered/sampling/test_original_logprobs.py :L52-L76](../../../../OSS/sglang/test/registered/sampling/test_original_logprobs.py#L52-L76) | .py | doc: Test original log probability alignment between SGLang and Hugging Face. defines: TestOriginalLogprob |
| [test/registered/sampling/test_penalty.py :L23-L47](../../../../OSS/sglang/test/registered/sampling/test_penalty.py#L23-L47) | .py | defines: TestPenalty |
| [test/registered/sampling/test_pytorch_sampling_backend.py :L22-L46](../../../../OSS/sglang/test/registered/sampling/test_pytorch_sampling_backend.py#L22-L46) | .py | defines: TestPyTorchSamplingBackend |
| [test/registered/sampling/test_sampling_mask.py :L59-L83](../../../../OSS/sglang/test/registered/sampling/test_sampling_mask.py#L59-L83) | .py | defines: TestSamplingMaskCapture, SamplingMaskTestMixin, TestSamplingMask, TestSamplingMaskPacking, TestSamplingMaskDeterministic, TestSamplingMaskPytorch, TestDistributedSamplingMask |
| [test/registered/sampling/test_seeded_sampling.py :L20-L44](../../../../OSS/sglang/test/registered/sampling/test_seeded_sampling.py#L20-L44) | .py | doc: A request's sampling seed is honored without --enable-deterministic-inference. defines: TestSeededGeneration |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
