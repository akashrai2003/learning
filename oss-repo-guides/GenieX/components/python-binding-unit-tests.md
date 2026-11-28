# Python Binding Unit Tests

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 11

## Responsibility and boundaries

Python Binding Unit Tests groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/python/tests/unit/test_chat_template_grammar.py:L26-L46`](../../../../OSS/GenieX/bindings/python/tests/unit/test_chat_template_grammar.py#L26-L46) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/python/tests/unit/test_chat_template_grammar.py:L26-L46`](../../../../OSS/GenieX/bindings/python/tests/unit/test_chat_template_grammar.py#L26-L46) | Declarations: def _make_grammar_buffers (L28); def test_copy_chat_template_grammar_owns_all_fields (L50); def test_build_sampler_retains_chat_grammar_buffers (L63); def test_tokenizer_preserves_default_string_and_opt_in_result (L86); def test_generate_forwards_template_grammar_to_sampler (L111); def test_default_sampler_has_no_template_grammar (L137); … 6 more |
| [`bindings/python/tests/unit/test_cli_load_banner.py:L15-L35`](../../../../OSS/GenieX/bindings/python/tests/unit/test_cli_load_banner.py#L15-L35) | Declarations: class _FakeLLM (L17); def _run_chat (L25); def test_banner_prints_backend_and_device_from_meta (L53); def test_banner_falls_back_to_args_device_when_meta_missing (L60); def test_banner_uses_backend_only_when_device_missing (L67) |
| [`bindings/python/tests/unit/test_decide_ffi.py:L9-L22`](../../../../OSS/GenieX/bindings/python/tests/unit/test_decide_ffi.py#L9-L22) | Declarations: def test_decide_output_keeps_owned_type_pointer (L11) |
| [`bindings/python/tests/unit/test_ensure_cached.py:L15-L35`](../../../../OSS/GenieX/bindings/python/tests/unit/test_ensure_cached.py#L15-L35) | Declarations: def _make_query (L17); def _fake_paths (L26); def test_ensure_cached_pulls_head_precision (L36) — pull() receives candidates[0].precision when none is specified.; def test_ensure_cached_explicit_precision_skips_query (L50) — An explicit precision bypasses query() entirely.; def test_ensure_cached_query_failure_falls_through (L64) — A query() GenieXError is swallowed and pull() is still called. |
| [`bindings/python/tests/unit/test_error_messages.py:L32-L52`](../../../../OSS/GenieX/bindings/python/tests/unit/test_error_messages.py#L32-L52) | Declarations: def _write_bundle (L34); def test_model_name_mismatch_raises_value_error (L40); def test_model_name_match_passes_through (L62); def test_read_bundle_metadata_missing_returns_none (L91); def test_reject_gguf_on_qairt_raises (L100); def test_reject_gguf_on_qairt_quotes_user_device_map (L105); … 22 more |
| [`bindings/python/tests/unit/test_modeling_decode.py:L14-L34`](../../../../OSS/GenieX/bindings/python/tests/unit/test_modeling_decode.py#L14-L34) | Declarations: def test_empty_and_null (L16); def test_ascii_roundtrip (L21); def test_well_formed_multibyte_roundtrip (L25); def test_truncated_multibyte_does_not_raise (L30); def test_truncated_emoji_does_not_raise (L39) |
| [`bindings/python/tests/unit/test_qairt_coerce.py:L11-L31`](../../../../OSS/GenieX/bindings/python/tests/unit/test_qairt_coerce.py#L11-L31) | Declarations: def test_qairt_coerces_user_n_gpu_layers_with_warning (L13); def test_qairt_coerces_user_n_ctx_with_warning (L20); def test_qairt_factory_defaults_pass_through_silently (L27); def test_llama_cpp_does_not_coerce_n_gpu_layers (L35) |
| [`bindings/python/tests/unit/test_quant_validation.py:L21-L41`](../../../../OSS/GenieX/bindings/python/tests/unit/test_quant_validation.py#L21-L41) | Declarations: def test_translate_unknown_error_with_quant_returns_value_error (L23); def test_translate_returns_none_when_quant_is_none (L31); def test_translate_returns_none_for_other_error_codes (L36); def test_resolve_model_sources_translates_quant_error (L43); def test_resolve_model_sources_passes_through_other_errors (L70) |
| [`bindings/python/tests/unit/test_sampler_config.py:L10-L24`](../../../../OSS/GenieX/bindings/python/tests/unit/test_sampler_config.py#L10-L24) | Declarations: def test_unset_fields_defer_to_plugin_defaults (L12); def test_explicit_zero_sets_field_bit (L19) |
| [`bindings/python/tests/unit/test_sdk_variant.py:L17-L37`](../../../../OSS/GenieX/bindings/python/tests/unit/test_sdk_variant.py#L17-L37) | Declarations: def fetcher (L19) — A fresh ``_sdk_fetch``, imported by path the way ``setup.py`` does.; def staged (L36) — Capture the asset and backend set fetch() would have downloaded.; def test_variant_picks_the_asset (L53); def test_unknown_variant_is_rejected (L59); def test_the_variant_is_linux_arm64_only (L65); def test_meta_sdist_drops_qairt (L72); … 2 more |
| [`bindings/python/tests/unit/test_streamer.py:L7-L26`](../../../../OSS/GenieX/bindings/python/tests/unit/test_streamer.py#L7-L26) | Declarations: def test_callback_enqueues_when_not_cancelled (L9); def test_cancel_drops_rejected_token_keeps_accepted (L17) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
