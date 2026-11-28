# Vllm / Entrypoints / Generate

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 18

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/generate` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/generate/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/generate/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/generate/api_router.py#L21`](../../../../OSS/vllm/vllm/entrypoints/generate/api_router.py#L21) | Python implementation module: register_generate_api_routers, init_generate_state. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `register_generate_api_routers` (L21), `init_generate_state` (L57). |
| [`vllm/entrypoints/generate/base/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/generate/base/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/generate/base/protocol.py#L55`](../../../../OSS/vllm/vllm/entrypoints/generate/base/protocol.py#L55) | Validate cache salts before they reach downstream cache backends. **Symbols:** `validate_cache_salt` (L55), `resolve_return_mm_kwargs_alias` (L74), `validate_request_mm_kwargs` (L85), `SpeculativeDecodingMetrics` (L113), `PerRequestMetrics` (L137), `RequestResponseMetadata` (L148), `JsonSchemaResponseFormat` (L153), `LegacyStructuralTag` (L162). |
| [`vllm/entrypoints/generate/base/serving.py#L41`](../../../../OSS/vllm/vllm/entrypoints/generate/base/serving.py#L41) | Build per-request timing metrics from `RequestStateStats`. **Symbols:** `build_per_request_timing_metrics` (L41), `build_spec_decoding_metrics` (L106), `GenerateBaseServing` (L123), `__init__` (L124), `_preflight` (L159), `create_streaming_error_response` (L173), `_raise_if_error` (L190), `_convert_generation_error_to_streaming_response` (L199). |
| [`vllm/entrypoints/generate/beam_search/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/generate/beam_search/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/generate/beam_search/offline.py#L44`](../../../../OSS/vllm/vllm/entrypoints/generate/beam_search/offline.py#L44) | Convert a packed int32 bitmask row to a list of allowed token IDs. **Symbols:** `_bitmask_to_token_ids` (L44), `BeamSearchOfflineMixin` (L58), `beam_search` (L61), `_beam_search_step` (L215), `_init_beam_search_structured_output` (L388), `_build_beam_sampling_params` (L448). |
| [`vllm/entrypoints/generate/beam_search/online.py#L27`](../../../../OSS/vllm/vllm/entrypoints/generate/beam_search/online.py#L27) | online serving for beam search. **Symbols:** `BeamSearchOnlineMixin` (L27), `beam_search` (L33). |
| [`vllm/entrypoints/generate/beam_search/utils.py#L22`](../../../../OSS/vllm/vllm/entrypoints/generate/beam_search/utils.py#L22) | A sequence for beam search. **Symbols:** `BeamSearchSequence` (L22), `get_prompt` (L40), `_build_encoder_decoder_inputs` (L66), `BeamSearchOutput` (L106), `BeamSearchInstance` (L115), `__init__` (L116), `get_beam_search_score` (L142), `create_sort_beams_key_function` (L166). |
| [`vllm/entrypoints/generate/factories.py#L16`](../../../../OSS/vllm/vllm/entrypoints/generate/factories.py#L16) | Python implementation module: get_generate_invocation_types. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `get_generate_invocation_types` (L16). |
| [`vllm/entrypoints/generate/generative_scoring/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/generate/generative_scoring/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/generate/generative_scoring/api_router.py#L26`](../../../../OSS/vllm/vllm/entrypoints/generate/generative_scoring/api_router.py#L26) | Python implementation module: generative_scoring, create_generative_scoring, register_generative_scoring_api_router. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `generative_scoring` (L26), `create_generative_scoring` (L41), `register_generative_scoring_api_router` (L60). |
| [`vllm/entrypoints/generate/generative_scoring/serving.py#L45`](../../../../OSS/vllm/vllm/entrypoints/generate/generative_scoring/serving.py#L45) | Generative Scoring implementation for generative models. **Symbols:** `GenerativeScoringRequest` (L45), `check_cache_salt_support` (L117), `GenerativeScoringItemResult` (L123), `GenerativeScoringResponse` (L138), `ServingGenerativeScoring` (L164), `__init__` (L178), `create_generative_scoring` (L193), `_build_prompts` (L361). |
| [`vllm/entrypoints/generate/label_reads.py#L18`](../../../../OSS/vllm/vllm/entrypoints/generate/label_reads.py#L18) | Reads that return the logprobs of chosen label tokens at chosen positions. **Symbols:** `LabelRead` (L18), `next_token_label_reads` (L25). |
| [`vllm/entrypoints/generate/structured_decisions/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/generate/structured_decisions/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/generate/structured_decisions/api_router.py#L29`](../../../../OSS/vllm/vllm/entrypoints/generate/structured_decisions/api_router.py#L29) | Python implementation module: structured_decisions, create_structured_decision, register_structured_decisions_api_router, init_structured_decisions_state. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `structured_decisions` (L29), `create_structured_decision` (L45), `register_structured_decisions_api_router` (L59), `init_structured_decisions_state` (L63). |
| [`vllm/entrypoints/generate/structured_decisions/protocol.py#L15`](../../../../OSS/vllm/vllm/entrypoints/generate/structured_decisions/protocol.py#L15) | Request and response models of the structured decisions API (/v1/systemone). **Symbols:** `QuestionSpec` (L15), `StructuredDecisionRequest` (L21), `check_cache_salt_support` (L62), `DecisionUsage` (L68), `QuestionDiagnostics` (L73), `JointCanvas` (L82), `JointDiagnostics` (L88), `StructuredDecisionResponse` (L92). |
| [`vllm/entrypoints/generate/structured_decisions/serving.py#L27`](../../../../OSS/vllm/vllm/entrypoints/generate/structured_decisions/serving.py#L27) | Python implementation module: parse_questions, ServingStructuredDecisions, _media, create_decision. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `parse_questions` (L27), `ServingStructuredDecisions` (L56), `_media` (L57), `create_decision` (L69). |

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

**Coverage ledger:** 18 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
