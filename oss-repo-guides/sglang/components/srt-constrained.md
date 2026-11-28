# SRT constrained

**Scope:** python/sglang/srt/constrained · **Tracked files:** 10 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/constrained/base_grammar_backend.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/constrained/base_grammar_backend.py#L41-L65) | .py | doc: The base class of a backend for grammar-guided constrained decoding. defines: GrammarStats, GrammarRow, BaseGrammarObject, GrammarMask, _grammar_key_contains_nul, InvalidGrammarObject,… |
| [python/sglang/srt/constrained/grammar_manager.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/constrained/grammar_manager.py#L37-L61) | .py | defines: GrammarManager |
| [python/sglang/srt/constrained/inkling2_grammar.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/constrained/inkling2_grammar.py#L40-L64) | .py | defines: json_response_grammar, constrain_json_response, compile_json_response, InklingJsonGrammar |
| [python/sglang/srt/constrained/json_schema_validation.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/constrained/json_schema_validation.py#L7-L31) | .py | doc: Detect JSON Schema constraints that grammar backends silently ignore. defines: UnsupportedJSONSchemaFeature, _escape_json_pointer, _iter_subschemas, _raise_unsupported, _string_constra… |
| [python/sglang/srt/constrained/llguidance_backend.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/constrained/llguidance_backend.py#L50-L74) | .py | doc: Constrained decoding with llguidance backend. defines: _get_or_init_mask_executor, fill_token_bitmask_batched, _normalize_eos_token_ids, _create_llguidance_tokenizer, GuidanceGrammar, … |
| [python/sglang/srt/constrained/outlines_backend.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/constrained/outlines_backend.py#L44-L68) | .py | doc: Constrained decoding with outlines backend. defines: OutlinesGrammar, OutlinesGrammarBackend, build_regex_from_object |
| [python/sglang/srt/constrained/reasoner_grammar_backend.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/constrained/reasoner_grammar_backend.py#L43-L67) | .py | doc: The baseclass of a backend for reasoner grammar-guided constrained decoding. defines: ReasonerGrammarObject, ReasonerGrammarBackend |
| [python/sglang/srt/constrained/torch_ops/token_filter_torch_ops.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/constrained/torch_ops/token_filter_torch_ops.py#L27-L51) | .py | doc: Torch fallback for token filter operations (non-CUDA devices and HIP). defines: set_token_filter_torch |
| [python/sglang/srt/constrained/utils.py :L4-L12](../../../../OSS/sglang/python/sglang/srt/constrained/utils.py#L4-L12) | .py | defines: is_legacy_structural_tag |
| [python/sglang/srt/constrained/xgrammar_backend.py :L68-L92](../../../../OSS/sglang/python/sglang/srt/constrained/xgrammar_backend.py#L68-L92) | .py | doc: Constrained decoding with xgrammar backend. defines: _allocate_token_bitmask, _apply_token_bitmask, XGrammarGrammar, TokenizerNotSupportedError, XGrammarGrammarBackend, demo_test |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
