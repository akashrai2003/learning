# Registered tests: unit/npu

**Scope:** test/registered/unit/npu · **Tracked files:** 5 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/npu/test_npu_arch35_capability.py :L12-L36](../../../../OSS/sglang/test/registered/unit/npu/test_npu_arch35_capability.py#L12-L36) | .py | defines: TestArch35Capability |
| [test/registered/unit/npu/test_npu_gemma_rmsnorm.py :L25-L49](../../../../OSS/sglang/test/registered/unit/npu/test_npu_gemma_rmsnorm.py#L25-L49) | .py | defines: test_srt_gemma_residual_reuses_precomputed_weight, test_srt_falls_back_to_torch_npu_on_wheels_without_the_provider |
| [test/registered/unit/npu/test_npu_kv_capability.py :L76-L100](../../../../OSS/sglang/test/registered/unit/npu/test_npu_kv_capability.py#L76-L100) | .py | doc: CPU-only tests for the Ascend DSA KV cache capability and its consumers. defines: _model_config, _NpuPatchedTestCase, TestResolveKvCapability, TestMlaKvCacheDim, _build_pool, TestNpuMl… |
| [test/registered/unit/npu/test_npu_scatter_pa_kv_cache.py :L18-L42](../../../../OSS/sglang/test/registered/unit/npu/test_npu_scatter_pa_kv_cache.py#L18-L42) | .py | defines: TestNPUScatterPaKVCache |
| [test/registered/unit/npu/test_sparsity_driven_kv_offload_config.py :L21-L45](../../../../OSS/sglang/test/registered/unit/npu/test_sparsity_driven_kv_offload_config.py#L21-L45) | .py | defines: _make_glm51_model_config, _glm_indexer_types, TestSparsityDrivenKVOffloadConfig, _import_manager_module, TestSparseKVRequestAllocHook |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
