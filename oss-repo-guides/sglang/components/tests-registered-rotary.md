# Registered tests: rotary

**Scope:** test/registered/rotary · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/rotary/test_mrope_axis_map.py :L21-L45](../../../../OSS/sglang/test/registered/rotary/test_mrope_axis_map.py#L21-L45) | .py | defines: build_mrope, select_by_axis, TestMRopeAxisMap |
| [test/registered/rotary/test_mrope_npu.py :L22-L46](../../../../OSS/sglang/test/registered/rotary/test_mrope_npu.py#L22-L46) | .py | doc: M-RoPE axis mapping on Ascend NPU. defines: TestMRotaryEmbeddingNpuSection |
| [test/registered/rotary/test_rope_cache_invalidation.py :L23-L47](../../../../OSS/sglang/test/registered/rotary/test_rope_cache_invalidation.py#L23-L47) | .py | defines: TestRopeCacheInvalidation |
| [test/registered/rotary/test_rope_rocm.py :L33-L57](../../../../OSS/sglang/test/registered/rotary/test_rope_rocm.py#L33-L57) | .py | defines: TestRotaryEmbeddingNative, TestRotaryEmbeddingAITer, TestDeepseekScalingRopeAiterGfx1250 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
