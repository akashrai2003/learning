# Registered tests: kernels/ops/mamba

**Scope:** test/registered/kernels/ops/mamba · **Tracked files:** 14 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/mamba/test_causal_conv1d.py :L55-L79](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_causal_conv1d.py#L55-L79) | .py | doc: Correctness coverage for the JIT depthwise causal conv1d kernels. defines: _assert_bitwise_equal, _tolerance, causal_conv1d_ref, causal_conv1d_update_ref, _make_fwd_inputs, _run_fwd, _… |
| [test/registered/kernels/ops/mamba/test_causal_conv1d_split_output.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_causal_conv1d_split_output.py#L16-L40) | .py | doc: Split convolution stores preserve varlen outputs, state, and graph replay. defines: TestSplitConvOutput |
| [test/registered/kernels/ops/mamba/test_fused_replay_state_indices.py :L47-L71](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_fused_replay_state_indices.py#L47-L71) | .py | doc: fused_replay_state_indices must be bit-identical to the unfused prep. defines: _reference_chain, TestFusedReplayStateIndices |
| [test/registered/kernels/ops/mamba/test_lfm_short_conv.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_lfm_short_conv.py#L29-L53) | .py | doc: Correctness coverage for the gate-fused LFM2 short convolution. defines: _inputs, _reference_prefill, _reference_decode, TestLFMShortConv |
| [test/registered/kernels/ops/mamba/test_mamba_replay_state_indices_bounded_variants.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_mamba_replay_state_indices_bounded_variants.py#L15-L39) | .py | doc: The Mamba replay state-indices kernel matches its reference chain for every replay batch size and defines: compiled_variants, TestMambaReplayStateIndices |
| [test/registered/kernels/ops/mamba/test_mtp_hicache.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_mtp_hicache.py#L39-L63) | .py | defines: _mamba_pool, test_hicache_restores_all_mtp_kv_and_conv_state |
| [test/registered/kernels/ops/mamba/test_qwen4_short_conv.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_qwen4_short_conv.py#L24-L48) | .py | doc: Correctness coverage for Qwen4 packed-varlen PLE short convolution. defines: _metadata, _inputs, _reference, TestQwen4ShortConv |
| [test/registered/kernels/ops/mamba/test_qwen4_short_conv_npu.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_qwen4_short_conv_npu.py#L19-L43) | .py | doc: NPU PLE convolution output and per-request state updates. defines: _make_case, _reference, test_ple_short_conv, test_ple_grouped_norm |
| [test/registered/kernels/ops/mamba/test_sconv_cache.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_sconv_cache.py#L22-L46) | .py | defines: test_update_sconv_cache_matches_reference, _extend_metadata, test_cached_continuations_match_full_prefill |
| [test/registered/kernels/ops/mamba/test_sconv_decode_metadata.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_sconv_decode_metadata.py#L26-L50) | .py | doc: fused_decode_sconv_metadata must be bit-identical to the unfused prep. defines: _reference, test_matches_unfused, test_all_pad |
| [test/registered/kernels/ops/mamba/test_sconv_extend_metadata.py :L87-L111](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_sconv_extend_metadata.py#L87-L111) | .py | doc: fused_extend_sconv_metadata must be bit-identical to the unfused prep. defines: _ref_extend, _ref_verify, _assert_equal, _cache_indices, test_extend_matches_unfused, test_verify_matche… |
| [test/registered/kernels/ops/mamba/test_sconv_tracking.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_sconv_tracking.py#L15-L39) | .py | doc: Tracking windows preserve Torch's floor division, clamping, and padded rows. defines: _reference, test_tracking_windows_and_padding, test_negative_offsets_large_prefixes_and_clamping, … |
| [test/registered/kernels/ops/mamba/test_transfer_mamba.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_transfer_mamba.py#L36-L60) | .py | doc: Unit tests for the Mamba JIT transfer kernel. defines: make_device_pool, make_host_pool, assert_host_mock_complete, fill_device_data, assert_host_matches_device, assert_device_matches_… |
| [test/registered/kernels/ops/mamba/test_verify_commit_triton.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/mamba/test_verify_commit_triton.py#L15-L39) | .py | defines: _reference, test_verify_commit_steps_matches_eager, _chain_reference, test_chain_commit_steps_matches_eager |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
