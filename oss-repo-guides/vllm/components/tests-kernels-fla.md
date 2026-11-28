# Tests / Kernels / Fla

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `tests/kernels/fla` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/kernels/fla/__init__.py`](../../../../OSS/vllm/tests/kernels/fla/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/kernels/fla/test_chunk_gated_delta_rule.py#L28`](../../../../OSS/vllm/tests/kernels/fla/test_chunk_gated_delta_rule.py#L28) | Regression/integration test surface: _run, test_checkpoints_are_states_at_their_offsets, test_checkpoints_reject_a_noncontiguous_output_buffer, test_offset_checkpoint_metadata_reuses_warmed_kernel, run. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_run` (L28), `test_checkpoints_are_states_at_their_offsets` (L44), `test_checkpoints_reject_a_noncontiguous_output_buffer` (L104), `test_offset_checkpoint_metadata_reuses_warmed_kernel` (L120), `run` (L132), `record_compile` (L145). |
| [`tests/kernels/fla/test_chunk_int64_offsets.py#L21`](../../../../OSS/vllm/tests/kernels/fla/test_chunk_int64_offsets.py#L21) | Regression/integration test surface: _skip_if_low_memory, test_chunk_delta_h_int64_seq_offset, randn, test_solve_tril_int64_offsets. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_skip_if_low_memory` (L21), `test_chunk_delta_h_int64_seq_offset` (L28), `randn` (L43), `test_solve_tril_int64_offsets` (L84). |
| [`tests/kernels/fla/test_fla_layernorm_guard.py#L22`](../../../../OSS/vllm/tests/kernels/fla/test_fla_layernorm_guard.py#L22) | Regression/integration test surface: layer_norm_ref, test_layer_norm_fwd_warmup_keys_cover_qwen_gdn, test_layer_norm_fwd_basic, test_layer_norm_fwd_with_gate, test_layer_norm_fwd_with_groups. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `layer_norm_ref` (L22), `test_layer_norm_fwd_warmup_keys_cover_qwen_gdn` (L112), `test_layer_norm_fwd_basic` (L173), `test_layer_norm_fwd_with_gate` (L215), `test_layer_norm_fwd_with_groups` (L268), `test_layer_norm_rows_per_block` (L327), `test_strided_input` (L354), `test_output_buffer_provided` (L391). |
| [`tests/kernels/fla/test_fused_gdn_post_conv.py#L29`](../../../../OSS/vllm/tests/kernels/fla/test_fused_gdn_post_conv.py#L29) | Regression/integration test surface: reference_post_conv, test_fused_post_conv_correctness, test_fused_post_conv_sanity, test_fused_post_conv_l0, test_fused_post_conv_int64_token_offset. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `reference_post_conv` (L29), `test_fused_post_conv_correctness` (L87), `test_fused_post_conv_sanity` (L162), `test_fused_post_conv_l0` (L203), `test_fused_post_conv_int64_token_offset` (L229), `test_fused_gdn_decode_post_conv_mtp_head_ratios` (L366), `test_fused_post_conv_prep_strided_ba_bitwise` (L497). |
| [`tests/kernels/fla/test_fused_recurrent_packed_decode.py#L33`](../../../../OSS/vllm/tests/kernels/fla/test_fused_recurrent_packed_decode.py#L33) | Regression/integration test surface: test_fused_recurrent_packed_decode_matches_reference, test_packed_decode_keeps_beta_in_fp32, test_packed_decode_supports_large_batch_head_grid, test_packed_decode_strided_ba_bitwise. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_fused_recurrent_packed_decode_matches_reference` (L33), `test_packed_decode_keeps_beta_in_fp32` (L138), `test_packed_decode_supports_large_batch_head_grid` (L169), `test_packed_decode_strided_ba_bitwise` (L193). |
| [`tests/kernels/fla/test_fused_sigmoid_gating_delta_rule.py#L26`](../../../../OSS/vllm/tests/kernels/fla/test_fused_sigmoid_gating_delta_rule.py#L26) | Regression/integration test surface: test_fused_sigmoid_gating_delta_rule_update_non_spec, test_fused_sigmoid_gating_delta_rule_update_spec. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_fused_sigmoid_gating_delta_rule_update_non_spec` (L26), `test_fused_sigmoid_gating_delta_rule_update_spec` (L117). |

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

**Coverage ledger:** 7 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
