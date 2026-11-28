# Src Model Loading GGUF And Vocabulary

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 6 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [GGML Core Graph And Tensor](ggml-core-graph-and-tensor.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete load path

Start at the public load API and follow into the loader constructor: [src/llama.cpp:L459](../../../../OSS/llama.cpp/src/llama.cpp#L459) → [src/llama-model-loader.cpp:L537](../../../../OSS/llama.cpp/src/llama-model-loader.cpp#L537). The loader interprets GGUF metadata and tensor records; architecture-specific model code consumes that metadata and asks for named tensors. Compare one converted tensor name/type with the loader lookup and the architecture field that stores it. Tokenizer metadata then initializes vocabulary behavior; use [vocabulary tokenization](../../../../OSS/llama.cpp/src/llama-vocab.cpp#L4651) as the next boundary.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [src/llama-hparams.cpp:L1](../../../../OSS/llama.cpp/src/llama-hparams.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-hparams.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/llama-hparams.h:L16](../../../../OSS/llama.cpp/src/llama-hparams.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-hparams.h#L16) — Defines or implements llama_expert_gating_func_type at L16, llama_swa_type at L24.
- [ ] [src/llama-model-loader.cpp:L22](../../../../OSS/llama.cpp/src/llama-model-loader.cpp#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model-loader.cpp#L22) — Defines or implements llama_file_version_name at L22, llama_ftype_name at L34.
- [ ] [src/llama-model-loader.h:L22](../../../../OSS/llama.cpp/src/llama-model-loader.h#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model-loader.h#L22) — Defines or implements llama_fver at L22, llama_model_loader at L30.
- [ ] [src/llama-vocab.cpp:L34](../../../../OSS/llama.cpp/src/llama-vocab.cpp#L34) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-vocab.cpp#L34) — Defines or implements naive_trie at L34, insert at L38.
- [ ] [src/llama-vocab.h:L11](../../../../OSS/llama.cpp/src/llama-vocab.h#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-vocab.h#L11) — Defines or implements llama_vocab_pre_type at L11, llama_metaspace_prepend_scheme at L84.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 08: Checkpoint parity, tokenization and cached generation](../../../originals/edge-inference-roadmap/weeks/week-08.md)
- [Module 07 — Tokenization, Embeddings, and Logits](../../../originals/inference-engineering-curriculum/modules/07-tokenization-embeddings-and-logits.md)
- [Module 24 — Low-Bit Formats: NF4, Codebooks, and GGUF](../../../originals/inference-engineering-curriculum/modules/24-low-bit-formats-nf4-codebooks-and-gguf.md)

### Combined weekly plans
- [Week 07: One reference Transformer](../../../weeks/week-07.md)
- [Week 09: Checkpoint parity and a small C++ forward path](../../../weeks/week-09.md)
- [Week 13: INT4 packing and real storage cost](../../../weeks/week-13.md)
- [Week 14: TorchAO, advanced quantization and low-bit limits](../../../weeks/week-14.md)
