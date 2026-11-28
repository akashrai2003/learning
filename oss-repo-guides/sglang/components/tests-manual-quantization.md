# Manual tests: quantization

**Scope:** test/manual/quantization · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/quantization/test_engram_extend_hash.py :L18-L42](../../../../OSS/sglang/test/manual/quantization/test_engram_extend_hash.py#L18-L42) | .py | doc: Standalone CUDA checks; imports only the kernel module, not a model/server. defines: fixture, reference, clone_inputs, ExtendHashTest |
| [test/manual/quantization/test_mxfp8_dispatch_cache.py :L19-L43](../../../../OSS/sglang/test/manual/quantization/test_mxfp8_dispatch_cache.py#L19-L43) | .py | doc: CPU-only safety checks for the metadata-validation cache. defines: TensorMetadata, DispatchCacheTest |
| [test/manual/quantization/test_quark_mxfp4_multi_gpu.py :L19-L43](../../../../OSS/sglang/test/manual/quantization/test_quark_mxfp4_multi_gpu.py#L19-L43) | .py | doc: Multi-GPU online MXFP4 (quark_mxfp4) requantization checks for gfx95x (MI355X). defines: TestDeepSeekR10528NVFP4ToMXFP4, TestFP8ToMXFP4DenseTP2, TestDeepSeekFP8ToMXFP4, TestKimiK2FP8To… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
