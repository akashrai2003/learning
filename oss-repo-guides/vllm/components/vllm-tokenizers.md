# Vllm / Tokenizers

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 15

## Component responsibility

This guide groups the tracked files owned by `vllm/tokenizers` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/tokenizers/__init__.py#L1`](../../../../OSS/vllm/vllm/tokenizers/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/tokenizers/alpamayo2_super.py#L68`](../../../../OSS/vllm/vllm/tokenizers/alpamayo2_super.py#L68) | Tokenizer for Alpamayo 2 Super. **Symbols:** `Alpamayo2SuperTokenizer` (L68), `from_pretrained` (L70). |
| [`vllm/tokenizers/deepseek_v32.py#L15`](../../../../OSS/vllm/vllm/tokenizers/deepseek_v32.py#L15) | Wraps a tokenizer to use the custom DeepSeek V3.2 chat template encoding. **Symbols:** `get_deepseek_v32_tokenizer` (L15), `_DeepseekV32Tokenizer` (L21), `apply_chat_template` (L22), `num_special_tokens_to_add` (L62), `get_added_vocab` (L65), `__reduce__` (L68), `DeepseekV32Tokenizer` (L77), `from_pretrained` (L79). |
| [`vllm/tokenizers/deepseek_v32_encoding.py#L59`](../../../../OSS/vllm/vllm/tokenizers/deepseek_v32_encoding.py#L59) | Python implementation module: to_json, tools_from_openai_format, tool_calls_from_openai_format, encode_arguments_to_dsml, render_tools, find_last_user_index. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `to_json` (L59), `tools_from_openai_format` (L66), `tool_calls_from_openai_format` (L70), `encode_arguments_to_dsml` (L80), `render_tools` (L101), `find_last_user_index` (L112), `render_message` (L121), `drop_thinking_messages` (L268). |
| [`vllm/tokenizers/deepseek_v4.py#L15`](../../../../OSS/vllm/vllm/tokenizers/deepseek_v4.py#L15) | Wraps a tokenizer to use the custom DeepSeek V4 chat template encoding. **Symbols:** `get_deepseek_v4_tokenizer` (L15), `_DeepseekV4Tokenizer` (L21), `apply_chat_template` (L22), `num_special_tokens_to_add` (L84), `get_added_vocab` (L87), `__reduce__` (L90), `DeepseekV4Tokenizer` (L99), `from_pretrained` (L101). |
| [`vllm/tokenizers/deepseek_v41.py#L21`](../../../../OSS/vllm/vllm/tokenizers/deepseek_v41.py#L21) | Like deepseek-recipe, follow each user turn whose tool results reference **Symbols:** `_reject_image_placeholder` (L21), `_normalize_messages` (L29), `_is_deferred` (L87), `_tool_schema` (L93), `_add_updated_tool_schemas` (L102), `get_deepseek_v41_tokenizer` (L126), `_DeepseekV41Tokenizer` (L131), `apply_chat_template` (L132). |
| [`vllm/tokenizers/deepseek_v41_encoding.py#L56`](../../../../OSS/vllm/vllm/tokenizers/deepseek_v41_encoding.py#L56) | Text encoding adapted from the DeepSeek V4.1 reference encoder. **Symbols:** `to_json` (L56), `tools_from_openai_format` (L64), `tool_calls_from_openai_format` (L69), `merge_tool_messages` (L80), `sort_tool_results_by_call_order` (L143), `render_reasoning_effort` (L207), `render_tools` (L256), `encode_arguments_to_dsml` (L271). |
| [`vllm/tokenizers/deepseek_v4_encoding.py#L118`](../../../../OSS/vllm/vllm/tokenizers/deepseek_v4_encoding.py#L118) | DeepSeek-V4 Encoding **Symbols:** `to_json` (L118), `tools_from_openai_format` (L126), `tool_calls_from_openai_format` (L131), `encode_arguments_to_dsml` (L142), `render_tools` (L172), `find_last_user_index` (L192), `flatten_content_blocks` (L206), `render_message` (L230). |
| [`vllm/tokenizers/detokenizer_utils.py#L11`](../../../../OSS/vllm/vllm/tokenizers/detokenizer_utils.py#L11) | Read the space marker from the tokenizer's pre_tokenizer config. **Symbols:** `_replace_none_with_empty` (L11), `_convert_tokens_to_string_with_added_encoders` (L17), `get_leading_space_marker` (L66), `_restore_leading_spaces` (L105), `convert_prompt_ids_to_tokens` (L119), `convert_ids_list_to_tokens` (L143), `detokenize_incrementally` (L176). |
| [`vllm/tokenizers/fastokens.py#L20`](../../../../OSS/vllm/vllm/tokenizers/fastokens.py#L20) | `fastokens` backend patch. **Symbols:** `apply_fastokens_patch` (L20). |
| [`vllm/tokenizers/hf.py#L21`](../../../../OSS/vllm/vllm/tokenizers/hf.py#L21) | Encode text with a best-effort mask of tokenizer-added special tokens. **Symbols:** `encode_with_special_tokens_mask` (L21), `ThreadSafeHFTokenizerMixin` (L35), `maybe_make_thread_pool` (L41), `_borrow_from_pool` (L64), `TokenizerPool` (L74), `apply_chat_template` (L75), `batch_decode` (L79), `batch_encode` (L83). |
| [`vllm/tokenizers/kimi_audio.py#L24`](../../../../OSS/vllm/vllm/tokenizers/kimi_audio.py#L24) | Tokenizer for Kimi-Audio using TikToken. **Symbols:** `_load_tiktoken_encoding` (L24), `KimiAudioTokenizer` (L52), `from_pretrained` (L56), `__init__` (L120), `_add_kimiaudio_special_tokens` (L174), `num_special_tokens_to_add` (L199), `all_special_tokens` (L203), `all_special_ids` (L207). |
| [`vllm/tokenizers/mistral.py#L48`](../../../../OSS/vllm/vllm/tokenizers/mistral.py#L48) | Truncates tool call IDs for Mistral's ID requirements. **Symbols:** `maybe_serialize_tool_calls` (L48), `truncate_tool_call_ids` (L87), `_validate_apply_chat_template_args` (L117), `validate_request_params` (L146), `_tekken_token_to_id` (L164), `tekken_convert_tokens_to_string` (L181), `MistralTokenizer` (L195), `from_pretrained` (L199). |
| [`vllm/tokenizers/protocol.py#L13`](../../../../OSS/vllm/vllm/tokenizers/protocol.py#L13) | Python implementation module: TokenizerLike, from_pretrained, num_special_tokens_to_add, all_special_tokens, all_special_ids, bos_token_id. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `TokenizerLike` (L13), `from_pretrained` (L15), `num_special_tokens_to_add` (L26), `all_special_tokens` (L30), `all_special_ids` (L34), `bos_token_id` (L38), `eos_token_id` (L42), `pad_token_id` (L46). |
| [`vllm/tokenizers/registry.py#L69`](../../../../OSS/vllm/vllm/tokenizers/registry.py#L69) | Gets a tokenizer for the given model name via HuggingFace or ModelScope. **Symbols:** `_TokenizerRegistry` (L69), `register` (L73), `load_tokenizer_cls` (L85), `load_tokenizer` (L94), `resolve_tokenizer_args` (L107), `tokenizer_args_from_config` (L193), `get_tokenizer` (L211), `cached_tokenizer_from_config` (L305). |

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

**Coverage ledger:** 15 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
