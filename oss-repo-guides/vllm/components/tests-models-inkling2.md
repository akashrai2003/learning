# Tests / Models / Inkling2

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `tests/models/inkling2` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/inkling2/test_allreduce.py#L18`](../../../../OSS/vllm/tests/models/inkling2/test_allreduce.py#L18) | Regression/integration test surface: _gather, _worker, test_fused_all_reduce_matches_unfused, _seq_parallel_worker, test_seq_parallel_matches_unsharded. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_gather` (L18), `_worker` (L24), `test_fused_all_reduce_matches_unfused` (L153), `_seq_parallel_worker` (L163), `test_seq_parallel_matches_unsharded` (L311). |
| [`tests/models/inkling2/test_attention.py#L32`](../../../../OSS/vllm/tests/models/inkling2/test_attention.py#L32) | Regression/integration test surface: shear_rel_logits, _ref_attention, test_e4m3_kv_load_preserves_all_byte_values_and_masks, load_values, test_portable_attention_dequantizes_kv_before_mma. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `shear_rel_logits` (L32), `_ref_attention` (L62), `test_e4m3_kv_load_preserves_all_byte_values_and_masks` (L97), `load_values` (L102), `test_portable_attention_dequantizes_kv_before_mma` (L123), `run` (L143), `test_inkling2_rel_attention` (L195), `test_inkling2_rel_decode_attention` (L319). |
| [`tests/models/inkling2/test_core_ops.py#L32`](../../../../OSS/vllm/tests/models/inkling2/test_core_ops.py#L32) | Regression/integration test surface: test_rms_norm_rounds_once_to_bf16, test_loop_norm_preserves_stacked_reference_and_graph, reference, _clip, _prologue_qr. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_rms_norm_rounds_once_to_bf16` (L32), `test_loop_norm_preserves_stacked_reference_and_graph` (L43), `reference` (L54), `_clip` (L71), `_prologue_qr` (L76), `test_qr_clip_rel_rounds_before_tau` (L153), `ref_clip` (L166), `test_prologue_shears_rel_logits` (L184). |
| [`tests/models/inkling2/test_dspark.py#L36`](../../../../OSS/vllm/tests/models/inkling2/test_dspark.py#L36) | Regression/integration test surface: test_mix_rmsnorm_rounds_once, test_markov_head_fold_and_softcapped_logits, normal, test_block_attention_anchored_window, rand. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_mix_rmsnorm_rounds_once` (L36), `test_markov_head_fold_and_softcapped_logits` (L49), `normal` (L56), `test_block_attention_anchored_window` (L97), `rand` (L105), `_all_reduce_norm_worker` (L145), `test_all_reduce_add_rmsnorm_matches_unfused` (L198). |
| [`tests/models/inkling2/test_model.py#L100`](../../../../OSS/vllm/tests/models/inkling2/test_model.py#L100) | Regression/integration test surface: _tiny_looped_llm, _prompt_logprobs, test_tiny_looped_model_decode_matches_prefill, test_tiny_looped_model_shared_cache, test_loop_serving_options_validation. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_tiny_looped_llm` (L100), `_prompt_logprobs` (L118), `test_tiny_looped_model_decode_matches_prefill` (L134), `test_tiny_looped_model_shared_cache` (L162), `test_loop_serving_options_validation` (L175), `test_portable_fp16_kv_config` (L207), `test_tiny_model_generates` (L252), `_record_moe_routing` (L322). |
| [`tests/models/inkling2/test_moe.py#L46`](../../../../OSS/vllm/tests/models/inkling2/test_moe.py#L46) | Regression/integration test surface: dequant_nvfp4, dequant_mxfp8, unshuffle_rows, r8c4_block_scales, random_nvfp4. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `dequant_nvfp4` (L46), `dequant_mxfp8` (L52), `unshuffle_rows` (L57), `r8c4_block_scales` (L62), `random_nvfp4` (L68), `random_mxfp8` (L74), `test_nvfp4_quantize_picks_better_of_four_and_six` (L80), `test_mxfp8_quantize_rounds_scale_up_to_power_of_two` (L109). |
| [`tests/models/inkling2/test_processing.py#L30`](../../../../OSS/vllm/tests/models/inkling2/test_processing.py#L30) | Regression/integration test surface: _raw, _png, processor, test_grid_covers_image_without_extra_column, test_transparency_composited_on_checkerboard. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_raw` (L30), `_png` (L34), `processor` (L41), `test_grid_covers_image_without_extra_column` (L52), `test_transparency_composited_on_checkerboard` (L68), `test_placeholder_expansion` (L85). |
| [`tests/models/inkling2/test_vision.py#L41`](../../../../OSS/vllm/tests/models/inkling2/test_vision.py#L41) | Regression/integration test surface: _rope, _normalize, _reference_image, test_packed_images_match_per_image_reference, test_gather_patches_matches_cpu_normalization. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_rope` (L41), `_normalize` (L55), `_reference_image` (L66), `test_packed_images_match_per_image_reference` (L109), `test_gather_patches_matches_cpu_normalization` (L135), `test_cuda_graph_replay_matches_eager` (L150). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 8 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
