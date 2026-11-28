# Diffusion tests: unit/attention

**Scope:** python/sglang/multimodal_gen/test/unit/attention · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_aiter_attention_impl.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_aiter_attention_impl.py#L15-L39) | .py | doc: AITer attention impl construction guards (ROCm-only; skipped elsewhere). defines: _impl_cls, _build, test_accepts_grouped_and_multi_query_kv_heads, test_rejects_kv_heads_that_do_not_di… |
| [python/sglang/multimodal_gen/test/unit/test_ascend_sparse_attention.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ascend_sparse_attention.py#L26-L50) | .py | doc: CPU contracts for configuration, dense reuse, and packed isolation. defines: _reference, backend, _impl, _metadata, _context, test_defaults_work_without_a5_quantization, test_explicit_… |
| [python/sglang/multimodal_gen/test/unit/test_attention_backend_autotune.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_attention_backend_autotune.py#L23-L47) | .py | doc: The rules the autotuner has to obey: only switch on a clear, correct win. defines: _Impl, _layer, stub, enabled_autotune, test_keeps_the_incumbent_without_a_clear_win, test_switches_wh… |
| [python/sglang/multimodal_gen/test/unit/test_attention_backend_override.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_attention_backend_override.py#L27-L51) | .py | doc: Per-request attention backend override: fail-fast validation and the defines: _batch, _fake_backend_cls, _fake_layer, TestSkipSoftmaxDispatch, TestMaybeOverrideAttentionBackend, TestLa… |
| [python/sglang/multimodal_gen/test/unit/test_attention_backend_selector.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_attention_backend_selector.py#L42-L66) | .py | defines: _ServerArgs, _FakeSDPABackend, _FakeFABackend, _FakeAITERBackend, _FakeSparseBackend, _FakePlatform, TestAttentionBackendFallback, TestComponentAttentionBackendScope |
| [python/sglang/multimodal_gen/test/unit/test_attention_bcg_outputs.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_attention_bcg_outputs.py#L19-L43) | .py | doc: DiT attention break points write their outputs into buffers allocated defines: _CountingImpl, _attention, TestAttentionBCGOutputs |
| [python/sglang/multimodal_gen/test/unit/test_cross_attention_backend_roles.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cross_attention_backend_roles.py#L13-L37) | .py | defines: _FakeAttentionImpl, _FakeAttentionBackend, test_local_attention_forwards_cross_attention_role, test_ltx2_derives_cross_attention_role_from_context, test_ltx2_forwards_required_atte… |
| [python/sglang/multimodal_gen/test/unit/test_cuda_attention_backend.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cuda_attention_backend.py#L37-L61) | .py | defines: FakeCudaPlatform, TestFlashInferFA2Selection, TestCudaAttentionBackendSelection, TestTrtllmGenSageMetadata, TestFlashAttentionForwardInto, TestFlashAttentionSingleSequence, TestFor… |
| [python/sglang/multimodal_gen/test/unit/test_hybrid_window_h3_attention.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_hybrid_window_h3_attention.py#L42-L66) | .py | doc: hybrid_window_attn_h3 must reproduce a masked dense softmax with exactly the VDN defines: window_mask_reference, _layout, _hybrid, _qkv, _masked_reference, _prepare_flash_attention, _i… |
| [python/sglang/multimodal_gen/test/unit/test_mxfp8_attention_selection.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_mxfp8_attention_selection.py#L17-L41) | .py | doc: CPU tests for opt-in Ascend MXFP8 attention backend selection. defines: MXFP8Config, ModelSlimConfig, TestMXFP8AttentionSelection |
| [python/sglang/multimodal_gen/test/unit/test_sparge_attention_backend.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sparge_attention_backend.py#L27-L51) | .py | defines: TestSpargeAttentionBackend |
| [python/sglang/multimodal_gen/test/unit/test_subblock_sparse_attention.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_subblock_sparse_attention.py#L40-L64) | .py | doc: SubBlock block-sparse attention backend. defines: _subblock_kernel_available, _FakeServerArgs, _patch_schedule, _patch_step, _dense_reference, _structured_qkv, _cosine, TestSubBlockSpa… |
| [python/sglang/multimodal_gen/test/unit/test_usp_attention_kv_gather.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_attention_kv_gather.py#L22-L46) | .py | defines: _SdpaAttention, _make_attention, _reference_attention, TestUSPAttentionKVGather, TestUlyssesAttentionKVGather, TestSpAttentionModeResolution, TestKVGatherCallSupport, TestReplicate… |
| [python/sglang/multimodal_gen/test/unit/test_usp_attention_replicated_prefix.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_attention_replicated_prefix.py#L26-L50) | .py | doc: Regression test for USPAttention GQA replicated-prefix head sharding. defines: _fake_input_all_to_all, _fake_output_all_to_all, _CaptureAttn, TestUSPAttentionReplicatedPrefix, TestUSPA… |
| [python/sglang/multimodal_gen/test/unit/test_video_sparse_attention.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_video_sparse_attention.py#L16-L40) | .py | defines: test_video_sparse_attention_tile_buffer_reuse_and_untile, test_vsa_forward_cur_topk_uses_padded_kv_block_count, test_vsa_cur_topk_clamps_to_valid_block_range |
| [python/sglang/multimodal_gen/test/unit/test_vsa_h3_attention.py :L44-L68](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vsa_h3_attention.py#L44-L68) | .py | doc: VSA-H3 backend contracts. defines: _build_metadata, _packed_qkv, _dense_reference, _impl, _run, test_zero_sparsity_matches_dense, test_zero_gate_is_noop_and_trained_gate_activates, tes… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
