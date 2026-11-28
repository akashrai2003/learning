# Manual tests: kernels

**Scope:** test/manual/kernels · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/kernels/attention/bench_unlimited_ocr_dash_mps.py :L25-L49](../../../../OSS/sglang/test/manual/kernels/attention/bench_unlimited_ocr_dash_mps.py#L25-L49) | .py | doc: Unlimited-OCR v2 DASH and MoE ops on Apple MPS: Metal kernels vs torch fallback. defines: _ms, _decode_inputs, bench_decode, bench_moe |
| [test/manual/kernels/attention/check_dsa_dequant_k_cache.py :L1-L2](../../../../OSS/sglang/test/manual/kernels/attention/check_dsa_dequant_k_cache.py#L1-L2) | .py | Python implementation/support module; follow imports and callers. |
| [test/manual/kernels/attention/check_dsa_transform_index.py :L1-L18](../../../../OSS/sglang/test/manual/kernels/attention/check_dsa_transform_index.py#L1-L18) | .py | Python implementation/support module; follow imports and callers. |
| [test/manual/kernels/attention/check_dsv4_dequant_k_cache.py :L1-L25](../../../../OSS/sglang/test/manual/kernels/attention/check_dsv4_dequant_k_cache.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [test/manual/kernels/attention/test_dsv4_trtllm_prefill.py :L23-L47](../../../../OSS/sglang/test/manual/kernels/attention/test_dsv4_trtllm_prefill.py#L23-L47) | .py | doc: Blackwell regression for DSv4 TRT-LLM long-query dispatch. defines: TestTrtllmPrefill |
| [test/manual/kernels/attention/test_flash_fwd_mla_sm100.py :L22-L46](../../../../OSS/sglang/test/manual/kernels/attention/test_flash_fwd_mla_sm100.py#L22-L46) | .py | doc: Correctness check and benchmark for FlashAttentionMLAForwardSm100 (SM100). defines: test_mla_kernel, timeit, benchmark_mla_kernel |
| [test/manual/kernels/attention/test_minimax_msa_fp8_parity.py :L46-L70](../../../../OSS/sglang/test/manual/kernels/attention/test_minimax_msa_fp8_parity.py#L46-L70) | .py | doc: Parity tests for MSA (fmha_sm100) all-fp8 sparse attention (fp8 attn-GEMM mode). defines: qdq, build_paged_inputs, make_topk_idx, _decode_setup, test_msa_fp8_decode_vs_triton_fp8, test… |
| [test/manual/kernels/bench_dense_swiglu_quant.py :L20-L44](../../../../OSS/sglang/test/manual/kernels/bench_dense_swiglu_quant.py#L20-L44) | .py | doc: Paired B200 MLP timing for dense SwiGLU fusion. defines: mlp, benchmark |
| [test/manual/kernels/bench_flux2_token_cat_nvfp4.py :L9-L33](../../../../OSS/sglang/test/manual/kernels/bench_flux2_token_cat_nvfp4.py#L9-L33) | .py | defines: _benchmark, _benchmark_wall, _run_case |
| [test/manual/kernels/bench_fused_op_dispatch.py :L29-L53](../../../../OSS/sglang/test/manual/kernels/bench_fused_op_dispatch.py#L29-L53) | .py | doc: Hot-path dispatch overhead microbenchmark for the unified ``BaseFusedOp``. defines: _OldStyleOp, _NewOp, _bench, main |
| [test/manual/kernels/benchmark/attention/bench_deepseek_v4_compress_state.py :L45-L69](../../../../OSS/sglang/test/manual/kernels/benchmark/attention/bench_deepseek_v4_compress_state.py#L45-L69) | .py | doc: Timing benchmark for the DeepSeek-V4 compress kernel: fp32 vs bf16 state pool. defines: ShapePreset, BenchResult, _shape_str, _mib, _tensor_mib, _time_us, _gbps, _benchmark_spec … |
| [test/manual/kernels/benchmark/attention/bench_gdn_replayssm_fold.py :L21-L45](../../../../OSS/sglang/test/manual/kernels/benchmark/attention/bench_gdn_replayssm_fold.py#L21-L45) | .py | doc: Microbenchmark for ``commit_gdn_replayssm_fold_all_layers`` (defaults match defines: _make_pool, _bench_bs, main |
| [test/manual/kernels/diffusion/bench_swiglu_fp8_rowwise.py :L24-L48](../../../../OSS/sglang/test/manual/kernels/diffusion/bench_swiglu_fp8_rowwise.py#L24-L48) | .py | doc: Compare packed SwiGLU + FP8 quantization with its standalone fusion. defines: benchmark, main |
| [test/manual/kernels/kvcache/test_dsa_get_k_scale_triton_kernel.py :L8-L32](../../../../OSS/sglang/test/manual/kernels/kvcache/test_dsa_get_k_scale_triton_kernel.py#L8-L32) | .py | defines: golden_torch_gen, get_k_and_s_triton |
| [test/manual/kernels/kvcache/test_dsa_index_k_cache.py :L14-L38](../../../../OSS/sglang/test/manual/kernels/kvcache/test_dsa_index_k_cache.py#L14-L38) | .py | doc: Correctness tests for DSA Indexer K/S Buffer Access with Fused Triton Kernels. defines: MockDSATokenToKVPool, create_test_buffer, torch_get_k, torch_get_s, TestGetKAndS, TestEdgeCases,… |
| [test/manual/kernels/quantization/check_dsa_quant_k_cache.py :L1-L25](../../../../OSS/sglang/test/manual/kernels/quantization/check_dsa_quant_k_cache.py#L1-L25) | .py | Python definitions: run_ans |
| [test/manual/kernels/quantization/test_act_quant_triton.py :L18-L42](../../../../OSS/sglang/test/manual/kernels/quantization/test_act_quant_triton.py#L18-L42) | .py | doc: Unit tests comparing TileLang and Triton implementations of activation quantization. defines: benchmark_kernel, check_accuracy, test_act_quant_comprehensive_benchmark |
| [test/manual/kernels/test_hisparse_prefetch.py :L57-L81](../../../../OSS/sglang/test/manual/kernels/test_hisparse_prefetch.py#L57-L81) | .py | doc: Extended tests for the HiSparse shared-index (plan-then-IO) prefetch. defines: test_plan_then_io_dsv4_matches_sync_swap_in, test_skip_io_probe_plans_without_moving_bytes, _pio_fresh, _… |
| [test/manual/kernels/test_reconstruct_tree_mask.py :L54-L78](../../../../OSS/sglang/test/manual/kernels/test_reconstruct_tree_mask.py#L54-L78) | .py | doc: Test the Triton implementation of ``reconstruct_indices_from_tree_mask``. defines: _make_valid_tree_mask, _reference, TestReconstructTreeMask |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
