# Src Tokenizer Sampler And Grammar

This module is part of the C++ inference runtime behind the public C API. Related declarations and implementations share ownership and state contracts: trace handle creation, model/context lifetimes, graph execution, errors, and cleanup together. Follow a public call through this module into GGML and back to outputs.

**Scope:** 4 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [Src Core API And Runtime Support](src-core-api-and-runtime-support.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete token path

Tokenization begins at [llama_vocab::tokenize](../../../../OSS/llama.cpp/src/llama-vocab.cpp#L4651); chat formatting and model-specific parser utilities live above it in common. After graph execution produces logits, the sampler chain created at [llama_sampler_chain_init](../../../../OSS/llama.cpp/src/llama-sampler.cpp#L871) applies ordered transforms and chooses the next token. Keep prompt rendering, token IDs, logits filtering, random selection, and decode state as distinct stages.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [src/llama-grammar.cpp:L22](../../../../OSS/llama.cpp/src/llama-grammar.cpp#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-grammar.cpp#L22) — Defines or implements decode_utf8 at L22, is_digit_char at L97.
- [ ] [src/llama-grammar.h:L11](../../../../OSS/llama.cpp/src/llama-grammar.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-grammar.h#L11) — Defines or implements llama_vocab at L11, llama_gretype at L14.
- [ ] [src/llama-sampler.cpp:L26](../../../../OSS/llama.cpp/src/llama-sampler.cpp#L26) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-sampler.cpp#L26) — Defines or implements ring_buffer at L26, front at L29.
- [ ] [src/llama-sampler.h:L7](../../../../OSS/llama.cpp/src/llama-sampler.h#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-sampler.h#L7) — Defines or implements llama_vocab at L7, llama_grammar at L8.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
