# Vllm / V1 / Structured Output

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/structured_output` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/structured_output/__init__.py#L41`](../../../../OSS/vllm/vllm/v1/structured_output/__init__.py#L41) | Where tokens start being fed to the grammar and being masked. **Symbols:** `ConstraintBounds` (L41), `StructuredOutputManager` (L52), `__init__` (L55), `_get_reasoner` (L116), `_get_backend` (L131), `grammar_init` (L163), `_create_grammar` (L187), `_fill_bitmasks` (L212). |
| [`vllm/v1/structured_output/backend_guidance.py#L68`](../../../../OSS/vllm/vllm/v1/structured_output/backend_guidance.py#L68) | Check if JSON schema contains features unsupported by guidance/llguidance. **Symbols:** `_walk_json_for_additional_properties` (L68), `has_guidance_unsupported_json_features` (L93), `check_object` (L96), `process_for_additional_properties` (L119), `GuidanceBackend` (L132), `is_tokenizer_supported` (L134), `_build_ll_tokenizer` (L159), `__post_init__` (L172). |
| [`vllm/v1/structured_output/backend_outlines.py#L38`](../../../../OSS/vllm/vllm/v1/structured_output/backend_outlines.py#L38) | Return True if there's a look-around/anchor before any consumer. **Symbols:** `OutlinesBackend` (L38), `__post_init__` (L39), `_compile_index` (L43), `compile_grammar` (L58), `destroy` (L88), `OutlinesGrammar` (L93), `accept_tokens` (L106), `rollback` (L139). |
| [`vllm/v1/structured_output/backend_types.py#L19`](../../../../OSS/vllm/vllm/v1/structured_output/backend_types.py#L19) | Request-level backend for structured output requests. **Symbols:** `StructuredOutputOptions` (L19), `StructuredOutputGrammar` (L31), `accept_tokens` (L35), `validate_tokens` (L51), `rollback` (L65), `fill_bitmask` (L75), `is_terminated` (L85), `reset` (L94). |
| [`vllm/v1/structured_output/backend_xgrammar.py#L38`](../../../../OSS/vllm/vllm/v1/structured_output/backend_xgrammar.py#L38) | Normalize a scalar or list-valued JSON Schema type. **Symbols:** `XgrammarBackend` (L38), `__post_init__` (L39), `compile_grammar` (L119), `destroy` (L197), `_create_compiler` (L202), `_filter_special_tokens` (L213), `XgrammarGrammar` (L234), `accept_tokens` (L250). |
| [`vllm/v1/structured_output/request.py#L21`](../../../../OSS/vllm/vllm/v1/structured_output/request.py#L21) | Python implementation module: StructuredOutputRequest, from_sampling_params, _check_grammar_completion, is_grammar_ready, grammar, grammar. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `StructuredOutputRequest` (L21), `from_sampling_params` (L36), `_check_grammar_completion` (L46), `is_grammar_ready` (L57), `grammar` (L61), `grammar` (L67), `structured_output_key` (L73), `get_structured_output_key` (L77). |
| [`vllm/v1/structured_output/utils.py#L45`](../../../../OSS/vllm/vllm/v1/structured_output/utils.py#L45) | Allocate a CPU token bitmask for structured output grammars. **Symbols:** `allocate_token_bitmask` (L45), `strip_speculative_padding` (L60), `compile_regex_with_timeout` (L74), `OutlinesVocabulary` (L113), `__init__` (L118), `get_outlines_cache_path` (L128), `OutlinesDiskCache` (L152), `__init__` (L163). |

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
