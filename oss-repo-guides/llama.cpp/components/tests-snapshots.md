# Tests Snapshots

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

- [ ] [tests/snapshots/deepseek-v3.1.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/deepseek-v3.1.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/deepseek-v3.1.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/gemma-3-4b-it.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/gemma-3-4b-it.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/gemma-3-4b-it.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/glm-4.6v.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/glm-4.6v.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/glm-4.6v.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/gpt-oss-120b.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/gpt-oss-120b.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/gpt-oss-120b.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/meta-llama-3.1-70b-instruct.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/meta-llama-3.1-70b-instruct.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/meta-llama-3.1-70b-instruct.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/nvidia-nemotron-3-nano-30b-a3b.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/nvidia-nemotron-3-nano-30b-a3b.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/nvidia-nemotron-3-nano-30b-a3b.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/qwen3-0.6b.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/qwen3-0.6b.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/qwen3-0.6b.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/qwen3-14b.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/qwen3-14b.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/qwen3-14b.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/qwen3-coder-next.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/qwen3-coder-next.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/qwen3-coder-next.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/qwen3.5-397b-a17b.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/qwen3.5-397b-a17b.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/qwen3.5-397b-a17b.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/qwen3.6-27b.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/qwen3.6-27b.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/qwen3.6-27b.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [tests/snapshots/step-3.5-flash.schema:L1](../../../../OSS/llama.cpp/tests/snapshots/step-3.5-flash.schema#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tests/snapshots/step-3.5-flash.schema#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
