# Tests / Models / Mistral

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `tests/models/mistral` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/mistral/mistral_large4/amd_specialized_decode/__init__.py`](../../../../OSS/vllm/tests/models/mistral/mistral_large4/amd_specialized_decode/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/models/mistral/mistral_large4/amd_specialized_decode/test_fp8_kv_cache.py#L29`](../../../../OSS/vllm/tests/models/mistral/mistral_large4/amd_specialized_decode/test_fp8_kv_cache.py#L29) | Regression/integration test surface: _on_gfx950, _randn, build_layer, vllm_fp8_rows, make_step. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_on_gfx950` (L29), `_randn` (L42), `build_layer` (L47), `vllm_fp8_rows` (L134), `make_step` (L145), `run_layer` (L171), `run_both` (L195), `test_fp8_cache_matches_bf16` (L211). |
| [`tests/models/mistral/mistral_large4/amd_specialized_decode/test_runtime.py#L21`](../../../../OSS/vllm/tests/models/mistral/mistral_large4/amd_specialized_decode/test_runtime.py#L21) | Regression/integration test surface: ml4_text_config, vllm_config, a4w4, test_off_by_default, test_switches. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `ml4_text_config` (L21), `vllm_config` (L42), `a4w4` (L75), `test_off_by_default` (L80), `test_switches` (L85), `test_refusal_lists_every_reason` (L95), `test_default_deny` (L126), `test_widths_are_graph_capture_sizes` (L130). |
| [`tests/models/mistral/test_fused_ops.py#L66`](../../../../OSS/vllm/tests/models/mistral/test_fused_ops.py#L66) | Regression/integration test surface: _rope_ref, _assert_close_ulp, _eager_config, rope, _inputs. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_rope_ref` (L66), `_assert_close_ulp` (L82), `_eager_config` (L93), `rope` (L100), `_inputs` (L114), `_ssmax_ref` (L124), `test_ssmax_scaling` (L136), `test_mla_rope_ssmax` (L145). |
| [`tests/models/mistral/test_ml4_dspark.py#L75`](../../../../OSS/vllm/tests/models/mistral/test_ml4_dspark.py#L75) | Regression/integration test surface: test_checkpoint_weight_mapping, _trainer_rnn_logits, test_rnn_markov_head_matches_trainer, _internal_embed_dspark_inputs, test_draft_block_embeddings_match_internal. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_checkpoint_weight_mapping` (L75), `_trainer_rnn_logits` (L79), `test_rnn_markov_head_matches_trainer` (L102), `_internal_embed_dspark_inputs` (L132), `test_draft_block_embeddings_match_internal` (L153), `test_sliding_window_matches_trainer_mask` (L182), `_InPlaceResidualLayer` (L204), `__init__` (L205). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
