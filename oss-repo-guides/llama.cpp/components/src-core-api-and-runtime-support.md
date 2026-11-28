# Src Core API And Runtime Support

This module is part of the C++ inference runtime behind the public C API. Related declarations and implementations share ownership and state contracts: trace handle creation, model/context lifetimes, graph execution, errors, and cleanup together. Follow a public call through this module into GGML and back to outputs.

**Scope:** 19 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [src/CMakeLists.txt:L1](../../../../OSS/llama.cpp/src/CMakeLists.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/CMakeLists.txt#L1) — Defines or implements llama_add_compile_flags at L1, file at L9.
- [ ] [src/llama-chat.cpp:L16](../../../../OSS/llama.cpp/src/llama-chat.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-chat.cpp#L16) — Defines or implements trim at L16, llm_chat_template_from_str at L85.
- [ ] [src/llama-chat.h:L7](../../../../OSS/llama.cpp/src/llama-chat.h#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-chat.h#L7) — Defines or implements llm_chat_template at L7, llama_chat_message at L66.
- [ ] [src/llama-cparams.cpp:L3](../../../../OSS/llama.cpp/src/llama-cparams.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-cparams.cpp#L3) — Defines or implements llama_max_parallel_sequences at L3.
- [ ] [src/llama-cparams.h:L10](../../../../OSS/llama.cpp/src/llama-cparams.h#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-cparams.h#L10) — Defines or implements llama_cparams at L10, llama_context_type at L65.
- [ ] [src/llama-ext.h:L40](../../../../OSS/llama.cpp/src/llama-ext.h#L40) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-ext.h#L40) — Defines or implements llama_context at L40, quantize_state_impl at L48.
- [ ] [src/llama-impl.cpp:L15](../../../../OSS/llama.cpp/src/llama-impl.cpp#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-impl.cpp#L15) — Defines or implements llama_logger_state at L15, llama_prefetch_rows at L22.
- [ ] [src/llama-impl.h:L23](../../../../OSS/llama.cpp/src/llama-impl.h#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-impl.h#L23) — Defines or implements LLAMA_ATTRIBUTE_FORMAT at L23, no_init at L39.
- [ ] [src/llama-io.cpp:L1](../../../../OSS/llama.cpp/src/llama-io.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-io.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/llama-io.h:L7](../../../../OSS/llama.cpp/src/llama-io.h#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-io.h#L7) — Defines or implements ggml_tensor at L7, llama_io_write_i at L9.
- [ ] [src/llama-kv-cells.h:L27](../../../../OSS/llama.cpp/src/llama-kv-cells.h#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cells.h#L27) — Defines or implements ctz64 at L27, llama_kv_cell_ext at L45.
- [ ] [src/llama-mmap.cpp:L51](../../../../OSS/llama.cpp/src/llama-mmap.cpp#L51) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-mmap.cpp#L51) — Defines or implements llama_format_win_err at L51, llama_file at L66.
- [ ] [src/llama-mmap.h:L12](../../../../OSS/llama.cpp/src/llama-mmap.h#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-mmap.h#L12) — Defines or implements llama_file at L12, llama_mmap at L13.
- [ ] [src/llama-version.h.in:L1](../../../../OSS/llama.cpp/src/llama-version.h.in#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-version.h.in#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [src/llama.cpp:L38](../../../../OSS/llama.cpp/src/llama.cpp#L38) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama.cpp#L38) — Defines or implements llama_flash_attn_type_name at L38, llama_load_mode_name at L50.
- [ ] [src/unicode-data.cpp:L1](../../../../OSS/llama.cpp/src/unicode-data.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/unicode-data.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/unicode-data.h:L9](../../../../OSS/llama.cpp/src/unicode-data.h#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/unicode-data.h#L9) — Defines or implements range_nfd at L9.
- [ ] [src/unicode.cpp:L16](../../../../OSS/llama.cpp/src/unicode.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/unicode.cpp#L16) — Defines or implements unicode_len_utf8 at L16, unicode_cpts_to_utf8 at L22.
- [ ] [src/unicode.h:L8](../../../../OSS/llama.cpp/src/unicode.h#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/unicode.h#L8) — Defines or implements unicode_cpt_flags at L8, as_uint at L62.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
