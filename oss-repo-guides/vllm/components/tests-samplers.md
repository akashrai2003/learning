# Tests / Samplers

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `tests/samplers` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/samplers/__init__.py`](../../../../OSS/vllm/tests/samplers/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/samplers/conftest.py#L12`](../../../../OSS/vllm/tests/samplers/conftest.py#L12) | Regression/integration test surface: skip_unsupported_flashinfer_sampler. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `skip_unsupported_flashinfer_sampler` (L12). |
| [`tests/samplers/test_beam_search.py#L54`](../../../../OSS/vllm/tests/samplers/test_beam_search.py#L54) | Regression/integration test surface: test_beam_search_stops_at_context_limit_per_prompt, test_beam_search_abort_returns_partial_outputs_and_continues_other_prompts, run_requests, test_beam_search_single_input, test_beam_search_with_concurrency_limit. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_beam_search_stops_at_context_limit_per_prompt` (L54), `test_beam_search_abort_returns_partial_outputs_and_continues_other_prompts` (L94), `run_requests` (L105), `test_beam_search_single_input` (L180), `test_beam_search_with_concurrency_limit` (L221), `test_beam_search_passes_multimodal_data` (L278), `test_beam_search_structured_output` (L352). |
| [`tests/samplers/test_beam_search_online.py#L42`](../../../../OSS/vllm/tests/samplers/test_beam_search_online.py#L42) | Regression/integration test surface: reset_warning_once, _Tokenizer, decode, _Renderer, get_tokenizer. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `reset_warning_once` (L42), `_Tokenizer` (L48), `decode` (L52), `_Renderer` (L60), `get_tokenizer` (L61), `_VllmConfig` (L65), `_check_supports_watermarking` (L70), `_InputProcessor` (L74). |
| [`tests/samplers/test_ignore_eos.py#L20`](../../../../OSS/vllm/tests/samplers/test_ignore_eos.py#L20) | Regression/integration test surface: test_ignore_eos. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_ignore_eos` (L20). |
| [`tests/samplers/test_logprobs.py#L20`](../../../../OSS/vllm/tests/samplers/test_logprobs.py#L20) | Regression/integration test surface: test_ranks. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_ranks` (L20). |
| [`tests/samplers/test_no_bad_words.py#L15`](../../../../OSS/vllm/tests/samplers/test_no_bad_words.py#L15) | Regression/integration test surface: _generate, TestOneTokenBadWord, setup_method, test_one_token_bad_word, _generate. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_generate` (L15), `TestOneTokenBadWord` (L38), `setup_method` (L44), `test_one_token_bad_word` (L52), `_generate` (L60), `_encode` (L70), `TestTwoTokenBadWord` (L74), `setup_method` (L83). |
| [`tests/samplers/test_non_finite_params.py#L17`](../../../../OSS/vllm/tests/samplers/test_non_finite_params.py#L17) | Regression/integration test surface: TestNonFiniteTemperature, test_non_finite_temperature_rejected, test_finite_temperature_accepted, TestNonFiniteRepetitionPenalty, test_non_finite_repetition_penalty_rejected. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TestNonFiniteTemperature` (L17), `test_non_finite_temperature_rejected` (L25), `test_finite_temperature_accepted` (L29), `TestNonFiniteRepetitionPenalty` (L36), `test_non_finite_repetition_penalty_rejected` (L44), `test_finite_repetition_penalty_accepted` (L48). |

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
