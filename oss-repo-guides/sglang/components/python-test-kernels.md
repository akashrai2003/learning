# Python package: test/kernels

**Scope:** python/sglang/test/kernels · **Tracked files:** 40 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 40 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/kernels/__init__.py](../../../../OSS/sglang/python/sglang/test/kernels/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/kernels/dcp.py :L6-L30](../../../../OSS/sglang/python/sglang/test/kernels/dcp.py#L6-L30) | .py | doc: Pure-torch reference for the DCP LSE-weighted combine kernel. defines: lse_weighted_combine_cpu |
| [python/sglang/test/kernels/deepseek_v4/__init__.py](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/kernels/deepseek_v4/common.py :L17-L41](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/common.py#L17-L41) | .py | defines: LegacyContext, PagedContext, make_legacy_context, make_paged_context, make_state_pool, to_seq_extend, run_compress_prefill, run_compress_decode … |
| [python/sglang/test/kernels/deepseek_v4/compress_state.py :L25-L49](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/compress_state.py#L25-L49) | .py | doc: DeepSeek-V4 compress cases with an fp32 and a bf16 state pool, built from one draw. defines: CompressSpec, CompressCase, _last_dim, _ape_len, _make_plan, _make_case, make_compress_pair |
| [python/sglang/test/kernels/deepseek_v4/dsv41_kv_quant_reference.py :L20-L44](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/dsv41_kv_quant_reference.py#L20-L44) | .py | doc: Independent V4.1 KV cache oracles (V41 fp8 and V41_FP4 layouts) for the store and reader tests. defines: quantize_to_e2m1_codes, dequantize_e2m1_codes, quantize_k_cache_v41_fp4, dequan… |
| [python/sglang/test/kernels/deepseek_v4/fp4_index_k_reference.py :L13-L37](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/fp4_index_k_reference.py#L13-L37) | .py | doc: Pure-torch readers for the DeepSeek-V4 FP4 index-K cache layouts. defines: read_fp4_index_k_split |
| [python/sglang/test/kernels/deepseek_v4/fp8_cvt.py :L13-L37](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/fp8_cvt.py#L13-L37) | .py | defines: make_name, _jit_fp8_cvt_module, cvt_fp8_e4m3 |
| [python/sglang/test/kernels/deepseek_v4/k_cache_reference.py :L22-L46](../../../../OSS/sglang/python/sglang/test/kernels/deepseek_v4/k_cache_reference.py#L22-L46) | .py | doc: References for the DeepSeek-V4 FP8 K cache (V4 layout): quantize, store, dequantize. defines: _quant_k_cache_fused_kernel, quant_to_nope_fp8_rope_bf16_pack_triton, set_k_and_s_torch, d… |
| [python/sglang/test/kernels/dsa_k_cache_reference.py :L7-L31](../../../../OSS/sglang/python/sglang/test/kernels/dsa_k_cache_reference.py#L7-L31) | .py | doc: Pure-torch reference for the DSA FP8 MLA K-cache quantizer. defines: _quantize_k_cache_ref |
| [python/sglang/test/kernels/dsa_transform_index.py :L10-L34](../../../../OSS/sglang/python/sglang/test/kernels/dsa_transform_index.py#L10-L34) | .py | doc: Pure-torch references for the DSA page-table index transform kernels. defines: transform_index_page_table_decode_ref, transform_index_page_table_prefill_ref |
| [python/sglang/test/kernels/extend_attention.py :L9-L33](../../../../OSS/sglang/python/sglang/test/kernels/extend_attention.py#L9-L33) | .py | doc: Reference for the Triton extend attention kernels: full prefill attention defines: redundant_attention |
| [python/sglang/test/kernels/fp8.py :L11-L35](../../../../OSS/sglang/python/sglang/test/kernels/fp8.py#L11-L35) | .py | doc: Shared input/reference construction for FP8 quantization tests. defines: TestFP8Base |
| [python/sglang/test/kernels/gluon_moe_reference.py :L11-L35](../../../../OSS/sglang/python/sglang/test/kernels/gluon_moe_reference.py#L11-L35) | .py | doc: Independent, dense PyTorch oracle for the GLM MXFP4 Gluon MoE tests. defines: dequantize_weight, quantize_dequantize, GluonMoeFixture |
| [python/sglang/test/kernels/kv_canary/__init__.py](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/kernels/kv_canary/_canary_helpers.py :L50-L74](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_canary_helpers.py#L50-L74) | .py | defines: FakeViolationLog, make_canary_buf, make_canary_buf_pair, make_log_pair, make_verify_plan, make_verify_plan_pair, make_write_plan, make_write_plan_pair … |
| [python/sglang/test/kernels/kv_canary/_constants.py :L1-L12](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_constants.py#L1-L12) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/kernels/kv_canary/_differential.py :L37-L61](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_differential.py#L37-L61) | .py | defines: _run_both_plan, _assert_plans_byte_equal, _run_both_verify, _run_both_write, ShrinkResult, shrink_inputs, _yield_simpler, run_verify_diff … |
| [python/sglang/test/kernels/kv_canary/_fixtures.py :L21-L45](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_fixtures.py#L21-L45) | .py | defines: make_lut, make_req_to_token, make_real_kv_source, make_real_kv_sources, clone_real_kv_sources, make_padding_mask, derive_plan_capacity, allocate_plan_pair … |
| [python/sglang/test/kernels/kv_canary/_fuzz_driver.py :L14-L38](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_fuzz_driver.py#L14-L38) | .py | defines: check_repro, run_fuzz_combo |
| [python/sglang/test/kernels/kv_canary/_hand_oracle.py :L10-L31](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_hand_oracle.py#L10-L31) | .py | doc: Hand-computed Python re-implementation of the real-kv-source fold, kept independent from defines: _fold_words, _hand_fold_partial, _hand_fold_all |
| [python/sglang/test/kernels/kv_canary/_invariants.py :L20-L44](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/_invariants.py#L20-L44) | .py | doc: Ref/real-independent invariant assertions for kv_canary kernel tests. defines: PlanInvariants, VerifyInvariants, WriteInvariants |
| [python/sglang/test/kernels/kv_canary/bench_cases.py :L22-L46](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/bench_cases.py#L22-L46) | .py | defines: BenchCase, _case, _is_realistic_extend_case, _dedupe_cases, build_fast_matrix_cases, build_full_matrix_cases, cases_to_x_vals, _one_real_kv_source … |
| [python/sglang/test/kernels/kv_canary/scatter_req_token_ids_reference.py :L6-L30](../../../../OSS/sglang/python/sglang/test/kernels/kv_canary/scatter_req_token_ids_reference.py#L6-L30) | .py | defines: scatter_req_token_ids_torch_reference |
| [python/sglang/test/kernels/lplb.py :L6-L30](../../../../OSS/sglang/python/sglang/test/kernels/lplb.py#L6-L30) | .py | doc: Pure-torch references for the LPLB CUDA kernels (testing only). defines: solve_ipm_torch_reference, dispatch_probability_torch_reference |
| [python/sglang/test/kernels/mhc.py :L6-L30](../../../../OSS/sglang/python/sglang/test/kernels/mhc.py#L6-L30) | .py | doc: Pure-torch references for the mHC (hyper-connection) kernels. defines: hc_split_sinkhorn_torch |
| [python/sglang/test/kernels/minimax_h3_vae.py :L21-L45](../../../../OSS/sglang/python/sglang/test/kernels/minimax_h3_vae.py#L21-L45) | .py | doc: Shared MiniMax-H3 VAE fixtures for CPU and CUDA integration tests. defines: _h3_tiny_vae, _h3_install_gate |
| [python/sglang/test/kernels/moe_align.py :L8-L32](../../../../OSS/sglang/python/sglang/test/kernels/moe_align.py#L8-L32) | .py | doc: Triton reference for ``moe_align_block_size`` shared by the JIT and AOT tests. defines: ceil_div, moe_align_block_size_stage1, moe_align_block_size_stage2, moe_align_block_size_stage3,… |
| [python/sglang/test/kernels/moe_lora.py :L6-L30](../../../../OSS/sglang/python/sglang/test/kernels/moe_lora.py#L6-L30) | .py | doc: Shared helpers for the MoE LoRA runner numerics tests. defines: cutedsl_ready, make_token_lora_mapping, standalone_output_allocation, rel_l2 |
| [python/sglang/test/kernels/multigpu.py :L29-L53](../../../../OSS/sglang/python/sglang/test/kernels/multigpu.py#L29-L53) | .py | doc: Multi-process / multi-GPU launching utilities (torchrun-based). defines: _kill_pgroup, _kill_descendants, _extract_num_gpus_override, multigpu_launch |
| [python/sglang/test/kernels/mxfp8.py :L6-L14](../../../../OSS/sglang/python/sglang/test/kernels/mxfp8.py#L6-L14) | .py | doc: Shared oracle for the swizzled MXFP8 producer tests. defines: assert_matches_flashinfer_mxfp8 |
| [python/sglang/test/kernels/nvfp4_kv_reference.py :L6-L27](../../../../OSS/sglang/python/sglang/test/kernels/nvfp4_kv_reference.py#L6-L27) | .py | doc: Pure-torch reference for TRT-LLM GenMHA's native NVFP4 V-scale layout. defines: nvfp4_v_scale_swizzle_indices |
| [python/sglang/test/kernels/paged_mqa.py :L18-L42](../../../../OSS/sglang/python/sglang/test/kernels/paged_mqa.py#L18-L42) | .py | doc: Shared FP8 paged MQA reference and inputs for the CuTe DSL and DeepGEMM tests. defines: ref_fp8_paged_mqa_logits, generate_paged_mqa_test_data, assert_paged_mqa_matches_ref |
| [python/sglang/test/kernels/per_token_group_quant.py :L21-L45](../../../../OSS/sglang/python/sglang/test/kernels/per_token_group_quant.py#L21-L45) | .py | doc: Triton-reference vs production per-token-group 8-bit quantization entry points. defines: _triton_per_token_group_quant_8bit_fuse_silu_and_mul, triton_per_token_group_quant_8bit, sglang… |
| [python/sglang/test/kernels/prefix_valid.py :L10-L34](../../../../OSS/sglang/python/sglang/test/kernels/prefix_valid.py#L10-L34) | .py | doc: Shared eager oracle and byte assertions for prefix-valid KV-cache tests. defines: make_kv_cache, assert_bytes_equal, assert_prefix_commit |
| [python/sglang/test/kernels/qknorm.py :L7-L19](../../../../OSS/sglang/python/sglang/test/kernels/qknorm.py#L7-L19) | .py | doc: PyTorch reference for the in-place Q/K RMSNorm kernels. defines: torch_impl_qknorm |
| [python/sglang/test/kernels/sam.py :L7-L31](../../../../OSS/sglang/python/sglang/test/kernels/sam.py#L7-L31) | .py | doc: PyTorch references for the SAM relative-position bias and window kernels. defines: sam_rel_pos_bias_reference, make_windows, window_unpartition_add_reference |
| [python/sglang/test/kernels/triton_sum.py :L21-L45](../../../../OSS/sglang/python/sglang/test/kernels/triton_sum.py#L21-L45) | .py | doc: Triton sum kernel for cross-CUDA-version bitwise parity. defines: triton_sum, _triton_sum_kernel |
| [python/sglang/test/kernels/unlimited_ocr_dash.py :L12-L36](../../../../OSS/sglang/python/sglang/test/kernels/unlimited_ocr_dash.py#L12-L36) | .py | doc: PyTorch references for the Unlimited-OCR v2 DASH attention kernels. defines: sparse_attn_reference, block_scores_reference, _entmax15_threshold, entmax_route_reference, win_bounds_refe… |
| [python/sglang/test/kernels/utils.py :L10-L34](../../../../OSS/sglang/python/sglang/test/kernels/utils.py#L10-L34) | .py | defines: multigpu_pytest_main, cuda_event_us |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
