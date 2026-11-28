# Registered tests: kernels/ops/speculative

**Scope:** test/registered/kernels/ops/speculative · **Tracked files:** 27 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 27 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/speculative/test_block_verification.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_block_verification.py#L28-L52) | .py | defines: _verify, _reference, test_matches_reference, _classic_block_verify, test_vocab_split_matches_classic_bitwise, test_block_accept_takes_the_classic_kernel_from_128_requests, test_acc… |
| [test/registered/kernels/ops/speculative/test_boundary_kv_fix_kernels.py :L49-L73](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_boundary_kv_fix_kernels.py#L49-L73) | .py | defines: _ref_stash_append, _ref_fill_and_locs, TestBoundaryKvFixKernels, _ref_rotate, TestRotateInputIds |
| [test/registered/kernels/ops/speculative/test_deterministic_fast_sample.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_deterministic_fast_sample.py#L16-L40) | .py | doc: Tests for seeded, batch-invariant EAGLE draft proposal sampling. defines: _sample, TestDeterministicFastSample |
| [test/registered/kernels/ops/speculative/test_dflash_domino.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dflash_domino.py#L16-L40) | .py | defines: TestDFlashDominoRollout |
| [test/registered/kernels/ops/speculative/test_dflash_grouped_conv.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dflash_grouped_conv.py#L15-L39) | .py | defines: test_matches_reference |
| [test/registered/kernels/ops/speculative/test_dflash_mla_ctx.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dflash_mla_ctx.py#L17-L41) | .py | defines: TestMlaContextKV |
| [test/registered/kernels/ops/speculative/test_dflash_ring_locs.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dflash_ring_locs.py#L21-L45) | .py | defines: test_block_locs_match_ring_locs, test_paged_block_locs_match_ring_locs |
| [test/registered/kernels/ops/speculative/test_draft_decode_kv_indices_read_table.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_draft_decode_kv_indices_read_table.py#L38-L62) | .py | doc: `generate_draft_decode_kv_indices` over the unified pool's read tables. defines: _run_kernel, TestDraftDecodeKVIndicesReadTable |
| [test/registered/kernels/ops/speculative/test_draft_decode_window.py :L62-L86](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_draft_decode_window.py#L62-L86) | .py | doc: Unit test: windowed draft-decode KV index builder (StreamingLLM sink + window). defines: _make_inputs, _run, _expected_kv_indptr, _expected_base, _expected_tree, TestDraftDecodeWindowK… |
| [test/registered/kernels/ops/speculative/test_draft_sampling.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_draft_sampling.py#L33-L57) | .py | doc: The one-pass Gumbel-max draft sample picks the same token as the three-op path. defines: _bits, _reference_fast_sample, _plant, _edge_rows, TestGumbelArgmax |
| [test/registered/kernels/ops/speculative/test_dspark_fused_kv_write.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dspark_fused_kv_write.py#L23-L47) | .py | defines: TestFusedKvNormRopeWrite |
| [test/registered/kernels/ops/speculative/test_dspark_markov_sample.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dspark_markov_sample.py#L16-L40) | .py | defines: _offset, _call, TestMarkovSampleStep |
| [test/registered/kernels/ops/speculative/test_dspark_markov_walk.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dspark_markov_walk.py#L30-L54) | .py | doc: Fused int8 DSpark markov walk (ops.speculative.dspark.markov_walk), synthetic W. defines: _vocab_for, Reference, _first_argmax, _synthetic_weights, _batch, case, test_greedy_matches_in… |
| [test/registered/kernels/ops/speculative/test_dspark_npu_dispatch.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_dspark_npu_dispatch.py#L39-L63) | .py | doc: Numerical coverage for DSpark's SGLang-to-NPU dispatch boundary. defines: TestDSparkNpuDispatch |
| [test/registered/kernels/ops/speculative/test_eagle_utils.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_eagle_utils.py#L19-L43) | .py | defines: test_verify_tree_greedy |
| [test/registered/kernels/ops/speculative/test_gather_spec_extras.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_gather_spec_extras.py#L16-L40) | .py | defines: _ref_gather, _make_buffers, TestGatherSpecExtras |
| [test/registered/kernels/ops/speculative/test_generate_draft_decode_window_kv_indices.py :L41-L65](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_generate_draft_decode_window_kv_indices.py#L41-L65) | .py | doc: `generate_draft_decode_window_kv_indices`: the multi-step draft's per-step defines: _run_kernel, _chain_slot, _reference, TestGenerateDraftDecodeWindowKVIndices |
| [test/registered/kernels/ops/speculative/test_inkling2_norm_spec_rocm.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_inkling2_norm_spec_rocm.py#L21-L45) | .py | doc: Inkling2's ROCm kernels against float64 / torch references, and their run-to-run defines: _no_grad, _rel, _attn_res_reference, test_block_attention_residual, test_split_attention_resid… |
| [test/registered/kernels/ops/speculative/test_lilicorr_cuda.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_lilicorr_cuda.py#L24-L48) | .py | defines: test_tiled_topk_lse_is_exact_against_the_reference, test_tied_bf16_logits_return_a_valid_selection, _walk_reference, _greedy_state, _greedy, _greedy_reference, test_greedy_path_mat… |
| [test/registered/kernels/ops/speculative/test_next_verify_prep.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_next_verify_prep.py#L19-L43) | .py | defines: test_prepare_integer_outputs, test_draft_extend_lengths, test_spec_mrope_positions_graph, test_draft_extend_layout_graph, test_chain_tree_graph, test_chain_tree_prepared_outputs_gr… |
| [test/registered/kernels/ops/speculative/test_ngram_utils.py :L13-L37](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_ngram_utils.py#L13-L37) | .py | defines: test_reconstruct_indices_from_tree_mask |
| [test/registered/kernels/ops/speculative/test_online_acceptance_estimator_kernels.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_online_acceptance_estimator_kernels.py#L23-L47) | .py | defines: _predict, TestAcceptanceEstimatorKernels |
| [test/registered/kernels/ops/speculative/test_reject_sampling_split.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_reject_sampling_split.py#L17-L41) | .py | defines: _inputs, _run, test_split_matches_stock_bitwise, test_single_tile_vocabulary_takes_the_stock_path, test_non_cuda_devices_take_the_stock_path, test_scratch_is_never_replaced_and_cou… |
| [test/registered/kernels/ops/speculative/test_spec_kv_indices_grid.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_spec_kv_indices_grid.py#L33-L57) | .py | doc: 2D (token-block) launches of the KV index-copy kernels must be defines: _npo2, _draft_inputs, _run_draft, TestSpecKvIndicesGrid |
| [test/registered/kernels/ops/speculative/test_spec_topk1.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_spec_topk1.py#L17-L41) | .py | defines: _make_logits_with_unique_argmax, TestSpecTopk1Triton |
| [test/registered/kernels/ops/speculative/test_speculative_sampling.py :L62-L86](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_speculative_sampling.py#L62-L86) | .py | defines: test_tree_speculative_sampling_target_only, test_target_only_sampling_cdf_boundaries, joint_top_k_top_p_case, test_eagle_preserves_original_top_p_nucleus, test_speculative_target_p… |
| [test/registered/kernels/ops/speculative/test_uniform_extend_translation.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/speculative/test_uniform_extend_translation.py#L18-L42) | .py | doc: Fused write gathering must reuse kernels across pool sizes and sink bad IDs. defines: TestUniformExtendTranslation |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
