# Tools Mtmd Tests

This multimodal module connects image/audio preprocessing and model-specific adapters to text inference. Shared interfaces carry encoded inputs and embeddings; model files specialize preprocessing/tensor contracts; tests and tools show end-to-end behavior.

**Scope:** 4 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tools/mtmd/tests/test-1-ground-truth.txt:L1](../../../../OSS/llama.cpp/tools/mtmd/tests/test-1-ground-truth.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/tests/test-1-ground-truth.txt#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tools/mtmd/tests/test-1-positive.png:L1](../../../../OSS/llama.cpp/tools/mtmd/tests/test-1-positive.png#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/tests/test-1-positive.png#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tools/mtmd/tests/test-deepseek-ocr.py:L25](../../../../OSS/llama.cpp/tools/mtmd/tests/test-deepseek-ocr.py#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/tests/test-deepseek-ocr.py#L25) — Defines or implements ModelSpec at L25, TestCase at L44.
- [ ] [tools/mtmd/tests/tests-requirements.txt:L1](../../../../OSS/llama.cpp/tools/mtmd/tests/tests-requirements.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/mtmd/tests/tests-requirements.txt#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
