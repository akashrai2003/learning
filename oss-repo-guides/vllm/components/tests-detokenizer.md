# Tests / Detokenizer

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `tests/detokenizer` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/detokenizer/__init__.py`](../../../../OSS/vllm/tests/detokenizer/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/detokenizer/test_check_stop_strings.py#L17`](../../../../OSS/vllm/tests/detokenizer/test_check_stop_strings.py#L17) | Regression/integration test surface: test_earliest_completing_stop_wins_regardless_of_list_order, test_earliest_completing_stop_include_in_output, test_completion_position_not_start_position, test_ties_broken_by_list_order, test_single_stop_in_window_unchanged. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_earliest_completing_stop_wins_regardless_of_list_order` (L17), `test_earliest_completing_stop_include_in_output` (L31), `test_completion_position_not_start_position` (L42), `test_ties_broken_by_list_order` (L57), `test_single_stop_in_window_unchanged` (L65), `test_no_match_and_empty_inputs_return_none` (L73). |
| [`tests/detokenizer/test_decode_stream_seed.py#L46`](../../../../OSS/vllm/tests/detokenizer/test_decode_stream_seed.py#L46) | Regression/integration test surface: _train, _byte_level, _byte_fallback, _metaspace, _wordpiece. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_train` (L46), `_byte_level` (L51), `_byte_fallback` (L67), `_metaspace` (L95), `_wordpiece` (L107), `_bpe_suffix` (L117), `_ctc` (L129), `hf_tokenizer` (L167). |
| [`tests/detokenizer/test_disable_detokenization.py#L11`](../../../../OSS/vllm/tests/detokenizer/test_disable_detokenization.py#L11) | Regression/integration test surface: test_computed_prefix_blocks. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_computed_prefix_blocks` (L11). |
| [`tests/detokenizer/test_min_tokens.py#L22`](../../../../OSS/vllm/tests/detokenizer/test_min_tokens.py#L22) | Regression/integration test surface: test_min_tokens_with_stop. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_min_tokens_with_stop` (L22). |
| [`tests/detokenizer/test_stop_reason.py#L26`](../../../../OSS/vllm/tests/detokenizer/test_stop_reason.py#L26) | Regression/integration test surface: vllm_model, test_stop_reason. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `vllm_model` (L26), `test_stop_reason` (L31). |
| [`tests/detokenizer/test_stop_string_while_stop_model_terminates.py#L15`](../../../../OSS/vllm/tests/detokenizer/test_stop_string_while_stop_model_terminates.py#L15) | Regression/integration test surface: include_stop_str_in_output, _DummyDetokenizer, __init__, decode_next, _make_request. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `include_stop_str_in_output` (L15), `_DummyDetokenizer` (L19), `__init__` (L20), `decode_next` (L23), `_make_request` (L28), `test_stop_string_while_stop_token_terminates` (L49), `test_stop_string_min_tokens_within_step` (L110), `test_stop_string_trims_speculative_overflow` (L147). |
| [`tests/detokenizer/test_stop_strings.py#L14`](../../../../OSS/vllm/tests/detokenizer/test_stop_strings.py#L14) | Regression/integration test surface: _test_stopping, _stop_basic, _stop_multi_tokens, _stop_partial_token, _stop_token_id. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_test_stopping` (L14), `_stop_basic` (L38), `_stop_multi_tokens` (L56), `_stop_partial_token` (L74), `_stop_token_id` (L92), `test_stop_strings` (L113). |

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
