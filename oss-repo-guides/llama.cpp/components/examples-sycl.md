# Examples SYCL

This example is a small executable lesson. Read build files, entry point, inputs, model/context creation, operation, output ownership, and cleanup as a unit. Compare API usage with library declarations and implementation.

**Scope:** 13 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Public Headers](ggml-public-headers.md), [Common Core Arguments Chat And Io](common-core-arguments-chat-and-io.md), [Src Core API And Runtime Support](src-core-api-and-runtime-support.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [examples/sycl/CMakeLists.txt:L5](../../../../OSS/llama.cpp/examples/sycl/CMakeLists.txt#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/CMakeLists.txt#L5) — Defines or implements set at L5, add_executable at L6.
- [ ] [examples/sycl/README.md:L1](../../../../OSS/llama.cpp/examples/sycl/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [examples/sycl/build.sh:L6](../../../../OSS/llama.cpp/examples/sycl/build.sh#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/build.sh#L6) — Defines or implements print_usage at L6.
- [ ] [examples/sycl/ls-sycl-device.cpp:L11](../../../../OSS/llama.cpp/examples/sycl/ls-sycl-device.cpp#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/ls-sycl-device.cpp#L11) — Defines or implements main at L11.
- [ ] [examples/sycl/run-llama2.sh:L1](../../../../OSS/llama.cpp/examples/sycl/run-llama2.sh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/run-llama2.sh#L1) — Automation script that orchestrates a build, test, release, or developer workflow.
- [ ] [examples/sycl/start-svr.sh:L7](../../../../OSS/llama.cpp/examples/sycl/start-svr.sh#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/start-svr.sh#L7) — Defines or implements Help at L7.
- [ ] [examples/sycl/test.sh:L7](../../../../OSS/llama.cpp/examples/sycl/test.sh#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/test.sh#L7) — Defines or implements Help at L7.
- [ ] [examples/sycl/update-ops-doc.sh:L1](../../../../OSS/llama.cpp/examples/sycl/update-ops-doc.sh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/update-ops-doc.sh#L1) — Automation script that orchestrates a build, test, release, or developer workflow.
- [ ] [examples/sycl/win-build-sycl.bat:L86](../../../../OSS/llama.cpp/examples/sycl/win-build-sycl.bat#L86) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/win-build-sycl.bat#L86) — Defines or implements build at L86.
- [ ] [examples/sycl/win-run-llama2.bat:L1](../../../../OSS/llama.cpp/examples/sycl/win-run-llama2.bat#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/win-run-llama2.bat#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [examples/sycl/win-start-svr.bat:L1](../../../../OSS/llama.cpp/examples/sycl/win-start-svr.bat#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/win-start-svr.bat#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [examples/sycl/win-test.bat:L1](../../../../OSS/llama.cpp/examples/sycl/win-test.bat#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/win-test.bat#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [examples/sycl/win-update-ops-doc.bat:L1](../../../../OSS/llama.cpp/examples/sycl/win-update-ops-doc.bat#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/sycl/win-update-ops-doc.bat#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
