# Requirements Root And Shared Files

This is a coherent repository/build/support module. Its files are grouped by directory and workflow; read configuration and interfaces first, then implementations, fixtures, and callers.

**Scope:** 11 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Repository Root And Governance](repository-root-and-governance.md), [Docs Root](docs-root.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [requirements/requirements-all.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-all.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-all.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-compare-llama-bench.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-compare-llama-bench.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-compare-llama-bench.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-convert_hf_to_gguf.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-convert_hf_to_gguf.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-convert_hf_to_gguf.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-convert_hf_to_gguf_update.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-convert_hf_to_gguf_update.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-convert_hf_to_gguf_update.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-convert_legacy_llama.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-convert_legacy_llama.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-convert_legacy_llama.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-convert_llama_ggml_to_gguf.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-convert_llama_ggml_to_gguf.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-convert_llama_ggml_to_gguf.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-convert_lora_to_gguf.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-convert_lora_to_gguf.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-convert_lora_to_gguf.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-gguf_editor_gui.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-gguf_editor_gui.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-gguf_editor_gui.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-server-bench.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-server-bench.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-server-bench.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [requirements/requirements-test-tokenizer-random.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-test-tokenizer-random.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-test-tokenizer-random.txt#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [requirements/requirements-tool_bench.txt:L1](../../../../OSS/llama.cpp/requirements/requirements-tool_bench.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/requirements/requirements-tool_bench.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
