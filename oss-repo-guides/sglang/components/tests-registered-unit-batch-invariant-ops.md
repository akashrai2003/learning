# Registered tests: unit/batch invariant ops

**Scope:** test/registered/unit/batch_invariant_ops · **Tracked files:** 6 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/batch_invariant_ops/test_batch_invariant_context.py :L14-L38](../../../../OSS/sglang/test/registered/unit/batch_invariant_ops/test_batch_invariant_context.py#L14-L38) | .py | defines: native_bmm, _assert_mode, test_scope_restores_dispatch, test_nested_scope_preserves_outer_dispatch |
| [test/registered/unit/batch_invariant_ops/test_batch_invariant_ops.py :L25-L49](../../../../OSS/sglang/test/registered/unit/batch_invariant_ops/test_batch_invariant_ops.py#L25-L49) | .py | defines: TestBatchInvariantOps |
| [test/registered/unit/batch_invariant_ops/test_fused_add_rms_norm_batch_invariant.py :L22-L46](../../../../OSS/sglang/test/registered/unit/batch_invariant_ops/test_fused_add_rms_norm_batch_invariant.py#L22-L46) | .py | doc: Batch-invariant fused residual add + RMSNorm. defines: _reference, TestFusedAddRMSNormBatchInvariant |
| [test/registered/unit/batch_invariant_ops/test_matmul_persistent_configs.py :L16-L40](../../../../OSS/sglang/test/registered/unit/batch_invariant_ops/test_matmul_persistent_configs.py#L16-L40) | .py | defines: TestMatmulPersistentConfigs, TestSegmentedMatmulLaunch |
| [test/registered/unit/batch_invariant_ops/test_qwen_batch_invariance.py :L20-L44](../../../../OSS/sglang/test/registered/unit/batch_invariant_ops/test_qwen_batch_invariance.py#L20-L44) | .py | defines: batch_invariant_mode, test_mm_out_batch_invariance, test_shared_expert_gate_batch_invariance |
| [test/registered/unit/batch_invariant_ops/test_segmented_matmul.py :L22-L46](../../../../OSS/sglang/test/registered/unit/batch_invariant_ops/test_segmented_matmul.py#L22-L46) | .py | doc: The gfx950 segmented batch-invariant matmul: bitwise checks on the GPU. defines: _inputs, _mm, TestSegmentedMatmul |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
