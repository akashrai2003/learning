# Docs / Mkdocs

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 19

## Component responsibility

This guide groups the tracked files owned by `docs/mkdocs` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/mkdocs/gen_files/generate_argparse.py#L32`](../../../../OSS/vllm/docs/mkdocs/gen_files/generate_argparse.py#L32) | Real base for classes that inherit from a mock. **Symbols:** `mock_if_no_torch` (L32), `MockBase` (L37), `__class_getitem__` (L40), `__get_pydantic_core_schema__` (L44), `PydanticMagicMock` (L48), `__init__` (L51), `__get_pydantic_core_schema__` (L56), `__mro_entries__` (L60). |
| [`docs/mkdocs/gen_files/generate_attention_backends.py#L62`](../../../../OSS/vllm/docs/mkdocs/gen_files/generate_attention_backends.py#L62) | Generates documentation table for attention backends showing feature support. **Symbols:** `find_class_in_ast` (L62), `find_method` (L70), `method_returns_true` (L78), `check_method_overrides` (L92), `_find_bool_class_var` (L97), `_parse_list_class_var` (L122), `_parse_return_list` (L143), `_get_parent_class_name` (L172). |
| [`docs/mkdocs/gen_files/generate_examples.py#L19`](../../../../OSS/vllm/docs/mkdocs/gen_files/generate_examples.py#L19) | Example class for generating documentation content from a given path. **Symbols:** `title` (L19), `Example` (L50), `main_file` (L72), `other_files` (L88), `is_code` (L101), `title` (L105), `fix_relative_links` (L117), `replace_link` (L132). |
| [`docs/mkdocs/gen_files/generate_metrics.py#L38`](../../../../OSS/vllm/docs/mkdocs/gen_files/generate_metrics.py#L38) | AST visitor to extract metric definitions. **Symbols:** `MetricExtractor` (L38), `__init__` (L41), `visit_Call` (L44), `_get_metric_type` (L62), `_extract_kwarg` (L73), `_get_string_value` (L80), `extract_metrics_from_file` (L87), `generate_markdown_table` (L101). |
| [`docs/mkdocs/gen_files/generate_quantization_tables.py#L110`](../../../../OSS/vllm/docs/mkdocs/gen_files/generate_quantization_tables.py#L110) | Generates the quantization reference tables for the docs. **Symbols:** `Source` (L110), `__init__` (L113), `error` (L118), `require` (L122), `dict_items` (L127), `strings` (L136), `elements` (L149), `_assignments` (L160). |
| [`docs/mkdocs/gen_files/generated_content.py#L27`](../../../../OSS/vllm/docs/mkdocs/gen_files/generated_content.py#L27) | Inline build-time generated content into existing docs pages. **Symbols:** `fill_markers` (L27). |
| [`docs/mkdocs/hooks/autoref_code.py#L48`](../../../../OSS/vllm/docs/mkdocs/hooks/autoref_code.py#L48) | MkDocs hook to automatically convert inline code references to API doc links. **Symbols:** `_has_docstring` (L48), `_module_path` (L55), `_index_file` (L64), `_build_index` (L97), `on_startup` (L124), `on_page_markdown` (L131), `_mask_block` (L145), `_replace` (L152). |
| [`docs/mkdocs/hooks/remove_announcement.py#L8`](../../../../OSS/vllm/docs/mkdocs/hooks/remove_announcement.py#L8) | Python implementation module: on_startup. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `on_startup` (L8). |
| [`docs/mkdocs/hooks/strip_nav_whitespace.py#L9`](../../../../OSS/vllm/docs/mkdocs/hooks/strip_nav_whitespace.py#L9) | Strip indentation from the header and nav, leaving page content alone. **Symbols:** `on_post_page` (L9). |
| [`docs/mkdocs/hooks/url_schemes.py#L63`](../../../../OSS/vllm/docs/mkdocs/hooks/url_schemes.py#L63) | MkDocs hook + markdown extension to enable the following links to render correctly, **Symbols:** `UrlSchemesPreprocessor` (L63), `__init__` (L66), `run` (L70), `replace_relative_link` (L76), `replace_github_link` (L94), `replace_docs_link` (L113), `SourceLinksTreeprocessor` (L146), `__init__` (L149). |
| [`docs/mkdocs/javascript/ask_ai_widget.js#L1`](../../../../OSS/vllm/docs/mkdocs/javascript/ask_ai_widget.js#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/javascript/edit_and_feedback.js#L1`](../../../../OSS/vllm/docs/mkdocs/javascript/edit_and_feedback.js#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/javascript/mathjax.js#L1`](../../../../OSS/vllm/docs/mkdocs/javascript/mathjax.js#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/javascript/reo.js#L1`](../../../../OSS/vllm/docs/mkdocs/javascript/reo.js#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/javascript/slack_and_forum.js#L1`](../../../../OSS/vllm/docs/mkdocs/javascript/slack_and_forum.js#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/overrides/main.html#L1`](../../../../OSS/vllm/docs/mkdocs/overrides/main.html#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/overrides/partials/nav.html#L1`](../../../../OSS/vllm/docs/mkdocs/overrides/partials/nav.html#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/overrides/partials/toc-item.html#L1`](../../../../OSS/vllm/docs/mkdocs/overrides/partials/toc-item.html#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docs/mkdocs/stylesheets/extra.css#L1`](../../../../OSS/vllm/docs/mkdocs/stylesheets/extra.css#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |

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

**Coverage ledger:** 19 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
