# Tests / Kernels / Models

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 11

## Component responsibility

This guide groups the tracked files owned by `tests/kernels/models` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/kernels/models/__init__.py`](../../../../OSS/vllm/tests/kernels/models/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/kernels/models/amd/__init__.py`](../../../../OSS/vllm/tests/kernels/models/amd/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/kernels/models/amd/test_dsv41_gfx942_cand_logits.py#L20`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_gfx942_cand_logits.py#L20) | Regression/integration test surface: _on_gfx942, _make_inputs, _make_candidates, _gather_reference, test_candidate_logits_bit_identical_to_dense. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_on_gfx942` (L20), `_make_inputs` (L37), `_make_candidates` (L60), `_gather_reference` (L79), `test_candidate_logits_bit_identical_to_dense` (L94). |
| [`tests/kernels/models/amd/test_dsv41_gfx942_decode_meta.py#L32`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_gfx942_decode_meta.py#L32) | Regression/integration test surface: _swa_case, _swa_buffers, _swa_old_ops, test_swa_decode_meta_matches_vllm_ops, _topk_case. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_swa_case` (L32), `_swa_buffers` (L77), `_swa_old_ops` (L90), `test_swa_decode_meta_matches_vllm_ops` (L141), `_topk_case` (L201), `test_topk_pack_matches_vllm` (L234), `test_topk_pack_from_row_lens_matches_vllm` (L262). |
| [`tests/kernels/models/amd/test_dsv41_gfx942_draft_lm_head.py#L29`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_gfx942_draft_lm_head.py#L29) | Regression/integration test surface: _skip_unless_gfx942, _set_gate, _LMHead, __init__, _processor. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_skip_unless_gfx942` (L29), `_set_gate` (L36), `_LMHead` (L45), `__init__` (L48), `_processor` (L58), `wvsplitk_rows` (L65), `counted` (L72), `_shard_under_skinny_cap` (L81). |
| [`tests/kernels/models/amd/test_dsv41_gfx942_fused_markov.py#L35`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_gfx942_fused_markov.py#L35) | Regression/integration test surface: _set_gate, _MarkovW2, __init__, _Model, __init__. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_set_gate` (L35), `_MarkovW2` (L45), `__init__` (L46), `_Model` (L56), `__init__` (L60), `compute_draft_logits` (L67), `markov_embed` (L70), `markov_bias` (L73). |
| [`tests/kernels/models/amd/test_dsv41_gfx942_sparse_indexer.py#L28`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_gfx942_sparse_indexer.py#L28) | Regression/integration test surface: _on_gfx942, gfx942_step, _make_step, _use_metadata, _run. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_on_gfx942` (L28), `gfx942_step` (L51), `_make_step` (L75), `_use_metadata` (L96), `_run` (L132), `_assert_same_top512` (L162), `_block_scores` (L185), `_assert_same_candidates` (L196). |
| [`tests/kernels/models/amd/test_dsv41_gfx942_topk.py#L23`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_gfx942_topk.py#L23) | Regression/integration test surface: _on_gfx942, gfx942_decode, _lengths, _seq_lens, _row_ends. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_on_gfx942` (L23), `gfx942_decode` (L43), `_lengths` (L55), `_seq_lens` (L62), `_row_ends` (L71), `_visible` (L79), `_row_sets` (L88), `_assert_same_top512` (L99). |
| [`tests/kernels/models/amd/test_dsv41_mono_gfx942.py#L30`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_mono_gfx942.py#L30) | Regression/integration test surface: _on_gfx942, _ld, _st, _rel_err, _keylist_reference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_on_gfx942` (L30), `_ld` (L80), `_st` (L85), `_rel_err` (L89), `_keylist_reference` (L96), `test_keylist_matches_torch_reference` (L119), `test_entry_seam_matches_torch` (L164), `_build_gemv` (L201). |
| [`tests/kernels/models/amd/test_dsv41_mxfp8_input_fusion.py#L21`](../../../../OSS/vllm/tests/kernels/models/amd/test_dsv41_mxfp8_input_fusion.py#L21) | Regression/integration test surface: _on_cdna4, _assert_same_mxfp8, test_silu_and_mul_mxfp8_matches_act_then_quant, test_mhc_pre_delayed_mxfp8_matches_mega_mhc_seam. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_on_cdna4` (L21), `_assert_same_mxfp8` (L32), `test_silu_and_mul_mxfp8_matches_act_then_quant` (L42), `test_mhc_pre_delayed_mxfp8_matches_mega_mhc_seam` (L59). |
| [`tests/kernels/models/amd/test_muse_spark_fused_markov.py#L41`](../../../../OSS/vllm/tests/kernels/models/amd/test_muse_spark_fused_markov.py#L41) | Regression/integration test surface: _MarkovW2, __init__, _Model, __init__, compute_draft_logits. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_MarkovW2` (L41), `__init__` (L42), `_Model` (L52), `__init__` (L56), `compute_draft_logits` (L72), `markov_embed` (L75), `markov_bias` (L78), `apply_output_logit_transform` (L82). |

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

**Coverage ledger:** 11 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
