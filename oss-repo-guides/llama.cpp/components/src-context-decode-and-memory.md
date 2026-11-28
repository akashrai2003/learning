# Src Context Decode And Memory

This module is part of the C++ inference runtime behind the public C API. Related declarations and implementations share ownership and state contracts: trace handle creation, model/context lifetimes, graph execution, errors, and cleanup together. Follow a public call through this module into GGML and back to outputs.

**Scope:** 28 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [Src Core API And Runtime Support](src-core-api-and-runtime-support.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete decode and state path

The public context factory [llama_init_from_model](../../../../OSS/llama.cpp/src/llama-context.cpp#L4454) validates parameters and constructs stateful context. A public batch is adapted to an internal micro-batch in [llama_context::decode](../../../../OSS/llama.cpp/src/llama-context.cpp#L5066); the C API forwards through [llama_decode](../../../../OSS/llama.cpp/src/llama-context.cpp#L5084). Memory is a family of strategies: ordinary KV storage, sliding-window variants, DSA/DSV4 compressed/indexed state, and recurrent/hybrid state. Follow model-selected memory creation through a batch update and reset; sequence IDs and positions determine what state is read or overwritten.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [src/llama-batch.cpp:L1145](../../../../OSS/llama.cpp/src/llama-batch.cpp#L1145) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-batch.cpp#L1145) — Defines or implements llama_batch at L1145, llama_batch_free at L1189.
- [ ] [src/llama-batch.h:L17](../../../../OSS/llama.cpp/src/llama-batch.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-batch.h#L17) — Defines or implements llama_ubatch at L17, equal_seqs at L18.
- [ ] [src/llama-context.cpp:L113](../../../../OSS/llama.cpp/src/llama-context.cpp#L113) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-context.cpp#L113) — Defines or implements ctx_type_to_graph_type at L113, llm_fused_op_probe at L121.
- [ ] [src/llama-context.h:L19](../../../../OSS/llama.cpp/src/llama-context.h#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-context.h#L19) — Defines or implements llama_model at L19, llama_batch_allocr at L20.
- [ ] [src/llama-kv-cache-dsa-iswa.cpp:L264](../../../../OSS/llama.cpp/src/llama-kv-cache-dsa-iswa.cpp#L264) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-dsa-iswa.cpp#L264) — Defines or implements status at L264.
- [ ] [src/llama-kv-cache-dsa-iswa.h:L13](../../../../OSS/llama.cpp/src/llama-kv-cache-dsa-iswa.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-dsa-iswa.h#L13) — Defines or implements llama_kv_cache_dsa_iswa at L13, llama_kv_cache_dsa_iswa_context at L80.
- [ ] [src/llama-kv-cache-dsa.cpp:L30](../../../../OSS/llama.cpp/src/llama-kv-cache-dsa.cpp#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-dsa.cpp#L30) — Defines or implements hparams_lid at L30, status at L210.
- [ ] [src/llama-kv-cache-dsa.h:L15](../../../../OSS/llama.cpp/src/llama-kv-cache-dsa.h#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-dsa.h#L15) — Defines or implements llama_kv_cache_dsa at L15, llama_kv_cache_dsa_context at L84.
- [ ] [src/llama-kv-cache-dsv4.cpp:L28](../../../../OSS/llama.cpp/src/llama-kv-cache-dsv4.cpp#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-dsv4.cpp#L28) — Defines or implements dsv4_comp_size at L28, dsv4_clear_tensor_stream at L32.
- [ ] [src/llama-kv-cache-dsv4.h:L11](../../../../OSS/llama.cpp/src/llama-kv-cache-dsv4.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-dsv4.h#L11) — Defines or implements llama_dsv4_comp_state at L11, layer at L55.
- [ ] [src/llama-kv-cache-iswa.cpp:L285](../../../../OSS/llama.cpp/src/llama-kv-cache-iswa.cpp#L285) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-iswa.cpp#L285) — Defines or implements status at L285.
- [ ] [src/llama-kv-cache-iswa.h:L14](../../../../OSS/llama.cpp/src/llama-kv-cache-iswa.h#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-iswa.h#L14) — Defines or implements llama_kv_cache_iswa at L14, llama_kv_cache_iswa_context at L100.
- [ ] [src/llama-kv-cache-msa.cpp:L30](../../../../OSS/llama.cpp/src/llama-kv-cache-msa.cpp#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-msa.cpp#L30) — Defines or implements n_swa at L30, kv at L181.
- [ ] [src/llama-kv-cache-msa.h:L14](../../../../OSS/llama.cpp/src/llama-kv-cache-msa.h#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache-msa.h#L14) — Defines or implements llama_kv_cache_msa at L14, get_n_seq_max at L70.
- [ ] [src/llama-kv-cache.cpp:L17](../../../../OSS/llama.cpp/src/llama-kv-cache.cpp#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache.cpp#L17) — Defines or implements ggml_is_power_of_2 at L17, ggml_gen_hadamard at L23.
- [ ] [src/llama-kv-cache.h:L11](../../../../OSS/llama.cpp/src/llama-kv-cache.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-kv-cache.h#L11) — Defines or implements llama_cparams at L11, llama_hparams at L12.
- [ ] [src/llama-memory-hybrid-idx.cpp:L322](../../../../OSS/llama.cpp/src/llama-memory-hybrid-idx.cpp#L322) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-hybrid-idx.cpp#L322) — Defines or implements llama_memory_hybrid_idx_ns at L322, llama_memory_hybrid_idx at L334.
- [ ] [src/llama-memory-hybrid-idx.h:L17](../../../../OSS/llama.cpp/src/llama-memory-hybrid-idx.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-hybrid-idx.h#L17) — Defines or implements llama_memory_hybrid_idx at L17, get_kpool at L83.
- [ ] [src/llama-memory-hybrid-iswa.cpp:L224](../../../../OSS/llama.cpp/src/llama-memory-hybrid-iswa.cpp#L224) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-hybrid-iswa.cpp#L224) — Defines or implements status at L224.
- [ ] [src/llama-memory-hybrid-iswa.h:L19](../../../../OSS/llama.cpp/src/llama-memory-hybrid-iswa.h#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-hybrid-iswa.h#L19) — Defines or implements llama_memory_hybrid_iswa at L19, llama_memory_hybrid_iswa_context at L93.
- [ ] [src/llama-memory-hybrid.cpp:L224](../../../../OSS/llama.cpp/src/llama-memory-hybrid.cpp#L224) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-hybrid.cpp#L224) — Defines or implements status at L224.
- [ ] [src/llama-memory-hybrid.h:L19](../../../../OSS/llama.cpp/src/llama-memory-hybrid.h#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-hybrid.h#L19) — Defines or implements llama_memory_hybrid at L19, llama_memory_hybrid_context at L94.
- [ ] [src/llama-memory-recurrent.cpp:L45](../../../../OSS/llama.cpp/src/llama-memory-recurrent.cpp#L45) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-recurrent.cpp#L45) — Defines or implements ggml_backend_buft_comparator at L45, operator at L46.
- [ ] [src/llama-memory-recurrent.h:L17](../../../../OSS/llama.cpp/src/llama-memory-recurrent.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory-recurrent.h#L17) — Defines or implements llama_memory_recurrent at L17, mem_cell at L93.
- [ ] [src/llama-memory.cpp:L11](../../../../OSS/llama.cpp/src/llama-memory.cpp#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory.cpp#L11) — Defines or implements llama_memory_status_combine at L11, llama_memory_status_is_fail at L52.
- [ ] [src/llama-memory.h:L11](../../../../OSS/llama.cpp/src/llama-memory.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-memory.h#L11) — Defines or implements llama_ubatch at L11, llama_batch_allocr at L13.
- [ ] [src/llama-moe-cache.cpp:L27](../../../../OSS/llama.cpp/src/llama-moe-cache.cpp#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-moe-cache.cpp#L27) — Defines or implements moe_cache_lru at L27, init at L58.
- [ ] [src/llama-moe-cache.h:L9](../../../../OSS/llama.cpp/src/llama-moe-cache.h#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-moe-cache.h#L9) — Defines or implements llama_model at L9, llm_graph_context at L10.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 04: Classes, RAII, moves and a minimal tensor](../../../originals/edge-inference-roadmap/weeks/week-04.md)
- [Week 10: A complete educational C++ inference engine](../../../originals/edge-inference-roadmap/weeks/week-10.md)
- [Module 48 — llama.cpp/ggml Internals and Contributions](../../../originals/inference-engineering-curriculum/modules/48-llamacpp-ggml-internals-and-contributions.md)
- [Capstone 01 — Reference Decoder](../../../originals/inference-engineering-curriculum/projects/01-reference-decoder.md)

### Combined weekly plans
- [Week 04: Autograd, RAII and the first case study](../../../weeks/week-04.md)
- [Week 09: Checkpoint parity and a small C++ forward path](../../../weeks/week-09.md)
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
