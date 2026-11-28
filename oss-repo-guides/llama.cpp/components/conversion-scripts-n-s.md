# Conversion Scripts N S

This module prepares or reads GGUF model data. Conversion maps source config and tensors into metadata, names, dimensions, and encoded blocks; the runtime loader consumes those contracts. Follow one tensor from framework mapping through serialization and the corresponding C++ expectation.

**Scope:** 30 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [conversion/nanbeige.py:L9](../../../../OSS/llama.cpp/conversion/nanbeige.py#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/nanbeige.py#L9) — Defines or implements NanbeigeModel at L9, set_gguf_parameters at L13.
- [ ] [conversion/nemotron.py:L20](../../../../OSS/llama.cpp/conversion/nemotron.py#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/nemotron.py#L20) — Defines or implements LiLiCorrDraftModel at L20, __init__ at L23.
- [ ] [conversion/olmo.py:L18](../../../../OSS/llama.cpp/conversion/olmo.py#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/olmo.py#L18) — Defines or implements OlmoModel at L18, set_gguf_parameters at L21.
- [ ] [conversion/openelm.py:L13](../../../../OSS/llama.cpp/conversion/openelm.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/openelm.py#L13) — Defines or implements OpenELMModel at L13, _make_divisible at L17.
- [ ] [conversion/orion.py:L8](../../../../OSS/llama.cpp/conversion/orion.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/orion.py#L8) — Defines or implements OrionModel at L8, set_vocab at L11.
- [ ] [conversion/pangu.py:L15](../../../../OSS/llama.cpp/conversion/pangu.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/pangu.py#L15) — Defines or implements PanguEmbeddedModel at L15, set_vocab at L18.
- [ ] [conversion/phi.py:L18](../../../../OSS/llama.cpp/conversion/phi.py#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/phi.py#L18) — Defines or implements Phi2Model at L18, set_gguf_parameters at L21.
- [ ] [conversion/pixtral.py:L10](../../../../OSS/llama.cpp/conversion/pixtral.py#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/pixtral.py#L10) — Defines or implements PixtralModel at L10, set_gguf_parameters at L15.
- [ ] [conversion/plamo.py:L17](../../../../OSS/llama.cpp/conversion/plamo.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/plamo.py#L17) — Defines or implements PlamoModel at L17, set_vocab at L20.
- [ ] [conversion/plm.py:L8](../../../../OSS/llama.cpp/conversion/plm.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/plm.py#L8) — Defines or implements PLMModel at L8, set_vocab at L11.
- [ ] [conversion/pockettts.py:L41](../../../../OSS/llama.cpp/conversion/pockettts.py#L41) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/pockettts.py#L41) — Defines or implements _tensor_shapes at L41, _has_voice_encoder at L49.
- [ ] [conversion/pplx_decider.py:L18](../../../../OSS/llama.cpp/conversion/pplx_decider.py#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/pplx_decider.py#L18) — Defines or implements _is_pplx_decider_checkpoint at L18, _load_pplx_decider_hparams at L30.
- [ ] [conversion/qwen.py:L19](../../../../OSS/llama.cpp/conversion/qwen.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/qwen.py#L19) — Defines or implements QwenModel at L19, token_bytes_to_string at L23.
- [ ] [conversion/qwen3tts.py:L41](../../../../OSS/llama.cpp/conversion/qwen3tts.py#L41) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/qwen3tts.py#L41) — Defines or implements Qwen3TTSTalkerModel at L41, __init__ at L56.
- [ ] [conversion/qwen3vl.py:L19](../../../../OSS/llama.cpp/conversion/qwen3vl.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/qwen3vl.py#L19) — Defines or implements Qwen3VLVisionModel at L19, __init__ at L20.
- [ ] [conversion/qwen4exp.py:L18](../../../../OSS/llama.cpp/conversion/qwen4exp.py#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/qwen4exp.py#L18) — Defines or implements Qwen4ExpTextModel at L18, __init__ at L38.
- [ ] [conversion/qwenvl.py:L21](../../../../OSS/llama.cpp/conversion/qwenvl.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/qwenvl.py#L21) — Defines or implements Qwen2VLModel at L21, set_gguf_parameters at L24.
- [ ] [conversion/raon1_mini.py:L14](../../../../OSS/llama.cpp/conversion/raon1_mini.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/raon1_mini.py#L14) — Defines or implements _renamed_key at L14, ValueError at L18.
- [ ] [conversion/refact.py:L13](../../../../OSS/llama.cpp/conversion/refact.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/refact.py#L13) — Defines or implements RefactModel at L13, set_vocab at L16.
- [ ] [conversion/ricursive.py:L15](../../../../OSS/llama.cpp/conversion/ricursive.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/ricursive.py#L15) — Defines or implements RicursiveModel at L15, __init__ at L18.
- [ ] [conversion/rwkv.py:L15](../../../../OSS/llama.cpp/conversion/rwkv.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/rwkv.py#L15) — Defines or implements Rwkv6Model at L15, set_vocab at L18.
- [ ] [conversion/sarashina2.py:L16](../../../../OSS/llama.cpp/conversion/sarashina2.py#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/sarashina2.py#L16) — Defines or implements Sarashina2VLTextModel at L16, filter_tensors at L20.
- [ ] [conversion/sensenova_u1.py:L13](../../../../OSS/llama.cpp/conversion/sensenova_u1.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/sensenova_u1.py#L13) — Defines or implements SenseNovaU1Model at L13, filter_tensors at L17.
- [ ] [conversion/smallthinker.py:L15](../../../../OSS/llama.cpp/conversion/smallthinker.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/smallthinker.py#L15) — Defines or implements SmallThinkerModel at L15, set_gguf_parameters at L18.
- [ ] [conversion/smolvlm.py:L13](../../../../OSS/llama.cpp/conversion/smolvlm.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/smolvlm.py#L13) — Defines or implements SmolVLMModel at L13, __init__ at L14.
- [ ] [conversion/soprano.py:L13](../../../../OSS/llama.cpp/conversion/soprano.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/soprano.py#L13) — Defines or implements _is_soprano_checkpoint at L13, _load_soprano_hparams at L28.
- [ ] [conversion/spark2_5.py:L14](../../../../OSS/llama.cpp/conversion/spark2_5.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/spark2_5.py#L14) — Defines or implements Spark2_5Model at L14, set_gguf_parameters at L17.
- [ ] [conversion/stablelm.py:L15](../../../../OSS/llama.cpp/conversion/stablelm.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/stablelm.py#L15) — Defines or implements StableLMModel at L15, set_vocab at L18.
- [ ] [conversion/starcoder.py:L8](../../../../OSS/llama.cpp/conversion/starcoder.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/starcoder.py#L8) — Defines or implements StarCoderModel at L8, set_gguf_parameters at L11.
- [ ] [conversion/step3.py:L20](../../../../OSS/llama.cpp/conversion/step3.py#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/step3.py#L20) — Defines or implements Step3VLVisionModel at L20, __init__ at L21.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
