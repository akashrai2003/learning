# GGUF Python Package And Tests

This module prepares or reads GGUF model data. Conversion maps source config and tensors into metadata, names, dimensions, and encoded blocks; the runtime loader consumes those contracts. Follow one tensor from framework mapping through serialization and the corresponding C++ expectation.

**Scope:** 28 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [gguf-py/LICENSE:L1](../../../../OSS/llama.cpp/gguf-py/LICENSE#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/LICENSE#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [gguf-py/README.md:L1](../../../../OSS/llama.cpp/gguf-py/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [gguf-py/examples/reader.py:L14](../../../../OSS/llama.cpp/gguf-py/examples/reader.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/examples/reader.py#L14) — Defines or implements read_gguf_file at L14.
- [ ] [gguf-py/examples/writer.py:L14](../../../../OSS/llama.cpp/gguf-py/examples/writer.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/examples/writer.py#L14) — Defines or implements writer_example at L14.
- [ ] [gguf-py/gguf/__init__.py:L1](../../../../OSS/llama.cpp/gguf-py/gguf/__init__.py#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/__init__.py#L1) — Python tool/module used for conversion, GGUF handling, testing, or project automation.
- [ ] [gguf-py/gguf/constants.py:L21](../../../../OSS/llama.cpp/gguf-py/gguf/constants.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/constants.py#L21) — Defines or implements Keys at L21, General at L22.
- [ ] [gguf-py/gguf/gguf.py:L1](../../../../OSS/llama.cpp/gguf-py/gguf/gguf.py#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/gguf.py#L1) — Python tool/module used for conversion, GGUF handling, testing, or project automation.
- [ ] [gguf-py/gguf/gguf_reader.py:L44](../../../../OSS/llama.cpp/gguf-py/gguf/gguf_reader.py#L44) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/gguf_reader.py#L44) — Defines or implements ReaderField at L44, contents at L62.
- [ ] [gguf-py/gguf/gguf_writer.py:L44](../../../../OSS/llama.cpp/gguf-py/gguf/gguf_writer.py#L44) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/gguf_writer.py#L44) — Defines or implements TensorInfo at L44, GGUFValue at L52.
- [ ] [gguf-py/gguf/lazy.py:L14](../../../../OSS/llama.cpp/gguf-py/gguf/lazy.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/lazy.py#L14) — Defines or implements LazyMeta at L14, __new__ at L16.
- [ ] [gguf-py/gguf/metadata.py:L19](../../../../OSS/llama.cpp/gguf-py/gguf/metadata.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/metadata.py#L19) — Defines or implements Metadata at L19, load at L61.
- [ ] [gguf-py/gguf/py.typed](../../../../OSS/llama.cpp/gguf-py/gguf/py.typed) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/py.typed) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [gguf-py/gguf/quants.py:L14](../../../../OSS/llama.cpp/gguf-py/gguf/quants.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/quants.py#L14) — Defines or implements quant_shape_to_byte_shape at L14, ValueError at L17.
- [ ] [gguf-py/gguf/scripts/gguf_convert_endian.py:L47](../../../../OSS/llama.cpp/gguf-py/gguf/scripts/gguf_convert_endian.py#L47) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/scripts/gguf_convert_endian.py#L47) — Defines or implements convert_byteorder at L47, ValueError at L66.
- [ ] [gguf-py/gguf/scripts/gguf_dump.py:L21](../../../../OSS/llama.cpp/gguf-py/gguf/scripts/gguf_dump.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/scripts/gguf_dump.py#L21) — Defines or implements get_file_host_endian at L21, dump_metadata at L32.
- [ ] [gguf-py/gguf/scripts/gguf_editor_gui.py:L50](../../../../OSS/llama.cpp/gguf-py/gguf/scripts/gguf_editor_gui.py#L50) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/scripts/gguf_editor_gui.py#L50) — Defines or implements TokenizerEditorDialog at L50, __init__ at L51.
- [ ] [gguf-py/gguf/scripts/gguf_hash.py:L30](../../../../OSS/llama.cpp/gguf-py/gguf/scripts/gguf_hash.py#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/scripts/gguf_hash.py#L30) — Defines or implements gguf_hash at L30, main at L89.
- [ ] [gguf-py/gguf/scripts/gguf_new_metadata.py:L23](../../../../OSS/llama.cpp/gguf-py/gguf/scripts/gguf_new_metadata.py#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/scripts/gguf_new_metadata.py#L23) — Defines or implements MetadataDetails at L23, get_field_data at L30.
- [ ] [gguf-py/gguf/scripts/gguf_set_metadata.py:L17](../../../../OSS/llama.cpp/gguf-py/gguf/scripts/gguf_set_metadata.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/scripts/gguf_set_metadata.py#L17) — Defines or implements minimal_example at L17, set_metadata at L44.
- [ ] [gguf-py/gguf/tensor_mapping.py:L8](../../../../OSS/llama.cpp/gguf-py/gguf/tensor_mapping.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/tensor_mapping.py#L8) — Defines or implements TensorNameMap at L8.
- [ ] [gguf-py/gguf/utility.py:L12](../../../../OSS/llama.cpp/gguf-py/gguf/utility.py#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/utility.py#L12) — Defines or implements fill_templated_filename at L12, model_weight_count_rounded_notation at L21.
- [ ] [gguf-py/gguf/vocab.py:L50](../../../../OSS/llama.cpp/gguf-py/gguf/vocab.py#L50) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/gguf/vocab.py#L50) — Defines or implements SpecialVocab at L50, __init__ at L61.
- [ ] [gguf-py/pyproject.toml:L1](../../../../OSS/llama.cpp/gguf-py/pyproject.toml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/pyproject.toml#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.
- [ ] [gguf-py/tests/__init__.py:L1](../../../../OSS/llama.cpp/gguf-py/tests/__init__.py#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/tests/__init__.py#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [gguf-py/tests/test_gguf_reader_validation.py:L8](../../../../OSS/llama.cpp/gguf-py/tests/test_gguf_reader_validation.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/tests/test_gguf_reader_validation.py#L8) — Defines or implements _write_gguf at L8, test_n_dims_upper_bound at L21.
- [ ] [gguf-py/tests/test_gguf_writer.py:L8](../../../../OSS/llama.cpp/gguf-py/tests/test_gguf_writer.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/tests/test_gguf_writer.py#L8) — Defines or implements test_tensor_filter_preserves_data_offsets at L8.
- [ ] [gguf-py/tests/test_metadata.py:L15](../../../../OSS/llama.cpp/gguf-py/tests/test_metadata.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/tests/test_metadata.py#L15) — Defines or implements TestMetadataMethod at L15, test_id_to_title at L17.
- [ ] [gguf-py/tests/test_quants.py:L32](../../../../OSS/llama.cpp/gguf-py/tests/test_quants.py#L32) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/gguf-py/tests/test_quants.py#L32) — Defines or implements ggml_init_params at L32, GGMLQuants at L40.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
