# Registered tests: unit/constrained

**Scope:** test/registered/unit/constrained · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/constrained/test_base_grammar_backend.py :L36-L60](../../../../OSS/sglang/test/registered/unit/constrained/test_base_grammar_backend.py#L36-L60) | .py | doc: Unit tests for sglang.srt.constrained.base_grammar_backend. defines: TestBaseGrammarBackend, TestCreateGrammarBackend, TestLlguidanceStructuralTagTriggerPairing, TestNulByteGrammarReje… |
| [test/registered/unit/constrained/test_grammar_cache.py :L36-L60](../../../../OSS/sglang/test/registered/unit/constrained/test_grammar_cache.py#L36-L60) | .py | doc: Unit tests for the bounded (LRU) compiled-grammar cache in BaseGrammarBackend. defines: _kb, _DummyGrammar, _StubBackend, _fill, _keys, TestGrammarCacheLRU, TestGrammarCacheByteBudget,… |
| [test/registered/unit/constrained/test_grammar_manager.py :L74-L98](../../../../OSS/sglang/test/registered/unit/constrained/test_grammar_manager.py#L74-L98) | .py | doc: Unit tests for sglang.srt.constrained.grammar_manager. defines: _make_scheduler, _make_req, _make_strict_inkling_backend, _token_allowed, TestGrammarManagerInit, TestProcessReqWithGram… |
| [test/registered/unit/constrained/test_json_schema_validation.py :L19-L43](../../../../OSS/sglang/test/registered/unit/constrained/test_json_schema_validation.py#L19-L43) | .py | doc: Unit tests for backend-specific JSON Schema prevalidation. defines: TestXGrammarJSONSchemaValidation, TestOutlinesJSONSchemaValidation, TestBackendJSONSchemaPrevalidation |
| [test/registered/unit/constrained/test_llguidance_accept_token.py :L18-L42](../../../../OSS/sglang/test/registered/unit/constrained/test_llguidance_accept_token.py#L18-L42) | .py | doc: A rejected GuidanceGrammar.accept_token must leave the matcher usable: defines: TestGuidanceAcceptTokenReject, TestGuidanceAcceptEosLiteral |
| [test/registered/unit/constrained/test_llguidance_batched_mask.py :L19-L43](../../../../OSS/sglang/test/registered/unit/constrained/test_llguidance_batched_mask.py#L19-L43) | .py | doc: Bitwise parity tests for llguidance's regular-decode batched mask fill. defines: TestLLGuidanceBatchedMask |
| [test/registered/unit/constrained/test_mistral_common_xgrammar.py :L16-L40](../../../../OSS/sglang/test/registered/unit/constrained/test_mistral_common_xgrammar.py#L16-L40) | .py | defines: _StubTekkenizer, _StubMistralTokenizer, _MistralCommonStub, _patched, _is_allowed, test_builds_tokenizer_info_over_full_vocab, test_json_schema_compiles_and_constrains, test_return… |
| [test/registered/unit/constrained/test_reasoner_grammar_backend.py :L52-L76](../../../../OSS/sglang/test/registered/unit/constrained/test_reasoner_grammar_backend.py#L52-L76) | .py | defines: _DummyTokenizer, _DummyGrammarBackend, _allowed_token_ids, TestReasonerGrammarObject, TestReasonerGrammarBackend, _RecordingGrammar, TestImplicitToolReasoningBoundary, TestImplicit… |
| [test/registered/unit/constrained/test_token_filter_ops.py :L20-L44](../../../../OSS/sglang/test/registered/unit/constrained/test_token_filter_ops.py#L20-L44) | .py | doc: Unit tests for token filter operations (Triton and Torch paths). defines: _get_allowed_tokens, TestSetTokenFilterTorch |
| [test/registered/unit/constrained/test_utils.py :L21-L45](../../../../OSS/sglang/test/registered/unit/constrained/test_utils.py#L21-L45) | .py | doc: Unit tests for sglang.srt.constrained.utils. defines: TestIsLegacyStructuralTag |
| [test/registered/unit/constrained/test_xgrammar_backend.py :L19-L43](../../../../OSS/sglang/test/registered/unit/constrained/test_xgrammar_backend.py#L19-L43) | .py | doc: Unit tests for the XGrammar constrained-decoding backend. defines: _EmptyTokenizer, TestXGrammarGrammarBackend |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
