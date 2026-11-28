# Tests / Entrypoints / Llm

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 11

## Component responsibility

This guide groups the tracked files owned by `tests/entrypoints/llm` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/entrypoints/llm/__init__.py`](../../../../OSS/vllm/tests/entrypoints/llm/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/entrypoints/llm/offline_mode/__init__.py`](../../../../OSS/vllm/tests/entrypoints/llm/offline_mode/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/entrypoints/llm/offline_mode/test_offline_mode.py#L54`](../../../../OSS/vllm/tests/entrypoints/llm/offline_mode/test_offline_mode.py#L54) | Regression/integration test surface: _create_runner, cache_models, test_offline_mode, disable_connect, _re_import_modules. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_create_runner` (L54), `cache_models` (L62), `test_offline_mode` (L73), `disable_connect` (L80), `_re_import_modules` (L107), `test_model_from_huggingface_offline` (L143), `disable_connect` (L150). |
| [`tests/entrypoints/llm/test_accuracy.py#L33`](../../../../OSS/vllm/tests/entrypoints/llm/test_accuracy.py#L33) | Regression/integration test surface: run_test, test_lm_eval_accuracy_v1_engine, test_lm_eval_accuracy_v1_engine_fp8_kv_cache. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `run_test` (L33), `test_lm_eval_accuracy_v1_engine` (L63), `test_lm_eval_accuracy_v1_engine_fp8_kv_cache` (L79). |
| [`tests/entrypoints/llm/test_chat.py#L12`](../../../../OSS/vllm/tests/entrypoints/llm/test_chat.py#L12) | Regression/integration test surface: text_llm, llm_for_failure_test, test_chat, test_multi_chat, test_chat_priority. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `text_llm` (L12), `llm_for_failure_test` (L22), `test_chat` (L38), `test_multi_chat` (L48), `test_chat_priority` (L68), `test_llm_chat_tokenization_no_double_bos` (L87), `thinking_llm` (L109), `test_chat_extra_kwargs` (L122). |
| [`tests/entrypoints/llm/test_collective_rpc.py#L11`](../../../../OSS/vllm/tests/entrypoints/llm/test_collective_rpc.py#L11) | Regression/integration test surface: test_model_inspection_requires_explicit_call, test_collective_rpc, echo_rank. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_model_inspection_requires_explicit_call` (L11), `test_collective_rpc` (L32), `echo_rank` (L42). |
| [`tests/entrypoints/llm/test_generate.py#L29`](../../../../OSS/vllm/tests/entrypoints/llm/test_generate.py#L29) | Regression/integration test surface: llm, test_rejects_torch_sdpa_for_decoder, test_multiple_sampling_params, test_multiple_priority, test_single_prompt_priority. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `llm` (L29), `test_rejects_torch_sdpa_for_decoder` (L43), `test_multiple_sampling_params` (L52), `test_multiple_priority` (L78), `test_single_prompt_priority` (L102), `test_max_model_len` (L112), `test_log_stats` (L132). |
| [`tests/entrypoints/llm/test_gpu_utilization.py#L7`](../../../../OSS/vllm/tests/entrypoints/llm/test_gpu_utilization.py#L7) | Regression/integration test surface: test_gpu_memory_utilization. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_gpu_memory_utilization` (L7). |
| [`tests/entrypoints/llm/test_prompt_validation.py#L12`](../../../../OSS/vllm/tests/entrypoints/llm/test_prompt_validation.py#L12) | Regression/integration test surface: test_empty_prompt, test_out_of_vocab_token, test_token_past_model_vocab, test_out_of_vocab_token_skip_tokenizer_init, test_require_mm_embeds. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_empty_prompt` (L12), `test_out_of_vocab_token` (L20), `test_token_past_model_vocab` (L28), `test_out_of_vocab_token_skip_tokenizer_init` (L43), `test_require_mm_embeds` (L57), `test_model_seed_out_of_numpy_range_fails_during_initialization` (L75). |
| [`tests/entrypoints/llm/test_renderer_workers_default.py#L18`](../../../../OSS/vllm/tests/entrypoints/llm/test_renderer_workers_default.py#L18) | Regression/integration test surface: _Stop, captured_engine_args, fake_engine_args, test_default_is_one, test_explicit_none_is_one. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_Stop` (L18), `captured_engine_args` (L23), `fake_engine_args` (L26), `test_default_is_one` (L34), `test_explicit_none_is_one` (L40), `test_explicit_value_is_kept` (L46), `test_from_engine_args_default_is_one` (L52), `fake_engine_args` (L59). |
| [`tests/entrypoints/llm/test_struct_output_generate.py#L168`](../../../../OSS/vllm/tests/entrypoints/llm/test_struct_output_generate.py#L168) | Regression/integration test surface: CarType, CarDescription, test_structured_output, test_structured_output_with_reasoning_matrices, test_structured_output_auto_mode. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `CarType` (L168), `CarDescription` (L175), `test_structured_output` (L185), `test_structured_output_with_reasoning_matrices` (L710), `test_structured_output_auto_mode` (L785), `test_guidance_ignore_eos_with_speculative_decoding` (L834), `test_guidance_no_additional_properties` (L874), `generate` (L902). |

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
