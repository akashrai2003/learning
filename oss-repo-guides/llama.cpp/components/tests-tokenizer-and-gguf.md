# Tests Tokenizer And GGUF

This test module expresses a behavioral or numerical contract for its subsystem. Read fixtures before assertions, then connect each assertion to the production path. Distinguish correctness tests from benchmarks and compatibility fixtures.

**Scope:** 12 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Core Graph And Tensor](ggml-core-graph-and-tensor.md), [Src Context Decode And Memory](src-context-decode-and-memory.md), [Tools Server Task And Slot Runtime](tools-server-task-and-slot-runtime.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tests/gguf-model-data.cpp:L21](../../../../OSS/llama.cpp/tests/gguf-model-data.cpp#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/gguf-model-data.cpp#L21) — Defines or implements gguf_buf_reader at L21, has_n_bytes at L28.
- [ ] [tests/gguf-model-data.h:L11](../../../../OSS/llama.cpp/tests/gguf-model-data.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/gguf-model-data.h#L11) — Defines or implements gguf_remote_tensor at L11, gguf_remote_model at L18.
- [ ] [tests/test-gguf-model-data.cpp:L13](../../../../OSS/llama.cpp/tests/test-gguf-model-data.cpp#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-gguf-model-data.cpp#L13) — Defines or implements main at L13.
- [ ] [tests/test-gguf.cpp:L19](../../../../OSS/llama.cpp/tests/test-gguf.cpp#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-gguf.cpp#L19) — Defines or implements handcrafted_file_type at L19, handcrafted_file_type_name at L60.
- [ ] [tests/test-tokenizer-0.cpp:L61](../../../../OSS/llama.cpp/tests/test-tokenizer-0.cpp#L61) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizer-0.cpp#L61) — Defines or implements read_tests at L61, main at L126.
- [ ] [tests/test-tokenizer-0.py:L1](../../../../OSS/llama.cpp/tests/test-tokenizer-0.py#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizer-0.py#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/test-tokenizer-0.sh:L1](../../../../OSS/llama.cpp/tests/test-tokenizer-0.sh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizer-0.sh#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/test-tokenizer-1-bpe.cpp:L17](../../../../OSS/llama.cpp/tests/test-tokenizer-1-bpe.cpp#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizer-1-bpe.cpp#L17) — Defines or implements main at L17, atexit at L78.
- [ ] [tests/test-tokenizer-1-spm.cpp:L18](../../../../OSS/llama.cpp/tests/test-tokenizer-1-spm.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizer-1-spm.cpp#L18) — Defines or implements main at L18, atexit at L67.
- [ ] [tests/test-tokenizer-random.py:L28](../../../../OSS/llama.cpp/tests/test-tokenizer-random.py#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizer-random.py#L28) — Defines or implements LibLlama at L28, __init__ at L34.
- [ ] [tests/test-tokenizers-repo.sh:L1](../../../../OSS/llama.cpp/tests/test-tokenizers-repo.sh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-tokenizers-repo.sh#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/test-unicode.cpp:L8](../../../../OSS/llama.cpp/tests/test-unicode.cpp#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/test-unicode.cpp#L8) — Defines or implements main at L8.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
