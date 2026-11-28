# Registered tests: unit/npu/attention

**Scope:** test/registered/unit/npu/attention · **Tracked files:** 9 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/npu/attention/test_npu_ascend_backend.py :L51-L75](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_ascend_backend.py#L51-L75) | .py | doc: Unit tests for the Ascend attention backends. defines: TestExpandDsaSparseIndices, TestReshapeKvForFiaNz, TestGenerateMaskFlag, TestGenerateAttnMask, TestGetAttentionMaskId, TestUpdate… |
| [test/registered/unit/npu/attention/test_npu_ascend_dsv4_backend.py :L64-L88](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_ascend_dsv4_backend.py#L64-L88) | .py | doc: Unit tests for sglang.srt.hardware_backend.npu.attention.ascend_dsv4_backend. defines: _per_step_draft_out_cache_loc, TestVerifyCompressPositions, TestMultiStepDraftCompressedLocs, Tes… |
| [test/registered/unit/npu/attention/test_npu_ascend_torch_native_backend.py :L19-L43](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_ascend_torch_native_backend.py#L19-L43) | .py | doc: Unit tests for sglang.srt.hardware_backend.npu.attention.ascend_torch_native_backend. defines: TestScaledDotProductAttentionWithSoftcapping, TestRunSdpaForwardExtend, TestRunSdpaForwar… |
| [test/registered/unit/npu/attention/test_npu_dcp.py :L64-L88](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_dcp.py#L64-L88) | .py | doc: CPU-only tests for the NPU DSA+DCP implementation. defines: _Mode, _FakeGroup, TestNpuDcpLengths, TestNpuDcpSparseIndexRemap, TestNpuDcpSparseAttentionContract, TestNpuDcpBufferAndLseH… |
| [test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py :L93-L117](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_dsv41_low_ratio_backend.py#L93-L117) | .py | doc: Unit tests for the DeepSeek-V4.1 low-ratio (NPU) path in defines: _Ds41Stub, setUpModule, _low_ratio_backend, _seed_graph_index_page_tables, _batch, _eager_ratio_metadata, _replay_deco… |
| [test/registered/unit/npu/attention/test_npu_flash_mla.py :L39-L63](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_flash_mla.py#L39-L63) | .py | doc: CPU coverage for DSpark FlashMLA and default non-speculative NPU decode. defines: backend, make_batch, test_eager_metadata_uses_device_lengths_without_cpu_mirror, test_flash_mla_reuses… |
| [test/registered/unit/npu/attention/test_npu_mla_prefix_cache.py :L28-L52](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_mla_prefix_cache.py#L28-L52) | .py | doc: MLA prefix compaction across partially filled request pages. defines: TestNpuMlaPrefixCache |
| [test/registered/unit/npu/attention/test_npu_mla_preprocess.py :L24-L48](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_mla_preprocess.py#L24-L48) | .py | doc: Unit tests for sglang.srt.hardware_backend.npu.attention.mla_preprocess. defines: TestRoundUp, TestTransdata, TestTransRopeWeight, TestIsFiaNz |
| [test/registered/unit/npu/attention/test_npu_paged_mtp.py :L22-L46](../../../../OSS/sglang/test/registered/unit/npu/attention/test_npu_paged_mtp.py#L22-L46) | .py | doc: CPU contract tests for DSpark device lengths and NPU graph routing. defines: source_method, backend, batch, test_eager_metadata_uses_valid_device_end_and_preserves_prefix, test_graph_r… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
