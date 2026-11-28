# Conversion Scripts A F

This module prepares or reads GGUF model data. Conversion maps source config and tensors into metadata, names, dimensions, and encoded blocks; the runtime loader consumes those contracts. Follow one tensor from framework mapping through serialization and the corresponding C++ expectation.

**Scope:** 35 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [conversion/__init__.py:L475](../../../../OSS/llama.cpp/conversion/__init__.py#L475) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/__init__.py#L475) — Defines or implements load_all_models at L475, __import__ at L481.
- [ ] [conversion/afmoe.py:L17](../../../../OSS/llama.cpp/conversion/afmoe.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/afmoe.py#L17) — Defines or implements AfmoeModel at L17, set_gguf_parameters at L20.
- [ ] [conversion/arctic.py:L20](../../../../OSS/llama.cpp/conversion/arctic.py#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/arctic.py#L20) — Defines or implements ArcticModel at L20, set_vocab at L23.
- [ ] [conversion/baichuan.py:L13](../../../../OSS/llama.cpp/conversion/baichuan.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/baichuan.py#L13) — Defines or implements BaichuanModel at L13, set_vocab at L16.
- [ ] [conversion/bailingmoe.py:L16](../../../../OSS/llama.cpp/conversion/bailingmoe.py#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/bailingmoe.py#L16) — Defines or implements BailingMoeModel at L16, set_vocab at L19.
- [ ] [conversion/bailingmoe3.py:L19](../../../../OSS/llama.cpp/conversion/bailingmoe3.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/bailingmoe3.py#L19) — Defines or implements BailingMoeV3Model at L19, __init__ at L26.
- [ ] [conversion/base.py:L69](../../../../OSS/llama.cpp/conversion/base.py#L69) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/base.py#L69) — Defines or implements SentencePieceTokenTypes at L69, ModelType at L78.
- [ ] [conversion/beam.py:L14](../../../../OSS/llama.cpp/conversion/beam.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/beam.py#L14) — Defines or implements BeamModel at L14, __init__ at L21.
- [ ] [conversion/bert.py:L19](../../../../OSS/llama.cpp/conversion/bert.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/bert.py#L19) — Defines or implements BertModel at L19, __init__ at L22.
- [ ] [conversion/bitnet.py:L13](../../../../OSS/llama.cpp/conversion/bitnet.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/bitnet.py#L13) — Defines or implements BitnetModel at L13, set_vocab at L16.
- [ ] [conversion/bloom.py:L17](../../../../OSS/llama.cpp/conversion/bloom.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/bloom.py#L17) — Defines or implements BloomModel at L17, set_gguf_parameters at L20.
- [ ] [conversion/chameleon.py:L17](../../../../OSS/llama.cpp/conversion/chameleon.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/chameleon.py#L17) — Defines or implements ChameleonModel at L17, set_gguf_parameters at L20.
- [ ] [conversion/chatglm.py:L13](../../../../OSS/llama.cpp/conversion/chatglm.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/chatglm.py#L13) — Defines or implements ChatGLMModel at L13, set_vocab_chatglm3 at L16.
- [ ] [conversion/chatterbox.py:L42](../../../../OSS/llama.cpp/conversion/chatterbox.py#L42) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/chatterbox.py#L42) — Defines or implements _has_file at L42, _is_turbo at L46.
- [ ] [conversion/clef.py:L19](../../../../OSS/llama.cpp/conversion/clef.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/clef.py#L19) — Defines or implements _is_clef_checkpoint at L19, _load_clef_hparams at L24.
- [ ] [conversion/clover.py:L14](../../../../OSS/llama.cpp/conversion/clover.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/clover.py#L14) — Defines or implements CloverMoeModel at L14, __init__ at L18.
- [ ] [conversion/codeshell.py:L8](../../../../OSS/llama.cpp/conversion/codeshell.py#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/codeshell.py#L8) — Defines or implements CodeShellModel at L8, set_gguf_parameters at L11.
- [ ] [conversion/cogvlm.py:L15](../../../../OSS/llama.cpp/conversion/cogvlm.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/cogvlm.py#L15) — Defines or implements CogVLMVisionModel at L15, set_gguf_parameters at L17.
- [ ] [conversion/command_r.py:L17](../../../../OSS/llama.cpp/conversion/command_r.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/command_r.py#L17) — Defines or implements CommandR2Model at L17, __init__ at L20.
- [ ] [conversion/dbrx.py:L13](../../../../OSS/llama.cpp/conversion/dbrx.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/dbrx.py#L13) — Defines or implements DbrxModel at L13, set_gguf_parameters at L16.
- [ ] [conversion/deci.py:L17](../../../../OSS/llama.cpp/conversion/deci.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/deci.py#L17) — Defines or implements DeciModel at L17, _ffn_mult_to_intermediate_size at L21.
- [ ] [conversion/deepseek.py:L22](../../../../OSS/llama.cpp/conversion/deepseek.py#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/deepseek.py#L22) — Defines or implements DeepseekOCRVisionModel at L22, __init__ at L26.
- [ ] [conversion/deepseek41.py:L22](../../../../OSS/llama.cpp/conversion/deepseek41.py#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/deepseek41.py#L22) — Defines or implements _is_prime at L22, all at L25.
- [ ] [conversion/domynedge.py:L7](../../../../OSS/llama.cpp/conversion/domynedge.py#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/domynedge.py#L7) — Defines or implements DomynEdgeModel at L7, set_gguf_parameters at L10.
- [ ] [conversion/dots1.py:L15](../../../../OSS/llama.cpp/conversion/dots1.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/dots1.py#L15) — Defines or implements Dots1Model at L15, __init__ at L18.
- [ ] [conversion/dots3.py:L19](../../../../OSS/llama.cpp/conversion/dots3.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/dots3.py#L19) — Defines or implements Dots3NoteModel at L19, index_tensors at L27.
- [ ] [conversion/dotsocr.py:L13](../../../../OSS/llama.cpp/conversion/dotsocr.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/dotsocr.py#L13) — Defines or implements DotsOCRVisionModel at L13, __init__ at L14.
- [ ] [conversion/drama3.py:L21](../../../../OSS/llama.cpp/conversion/drama3.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/drama3.py#L21) — Defines or implements load_codec at L21, fold_conv at L26.
- [ ] [conversion/dream.py:L13](../../../../OSS/llama.cpp/conversion/dream.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/dream.py#L13) — Defines or implements DreamModel at L13, get_vocab_base at L16.
- [ ] [conversion/ernie.py:L19](../../../../OSS/llama.cpp/conversion/ernie.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/ernie.py#L19) — Defines or implements Ernie4_5Model at L19, set_vocab at L22.
- [ ] [conversion/exaone.py:L19](../../../../OSS/llama.cpp/conversion/exaone.py#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/exaone.py#L19) — Defines or implements ExaoneModel at L19, set_gguf_parameters at L22.
- [ ] [conversion/falcon.py:L15](../../../../OSS/llama.cpp/conversion/falcon.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/falcon.py#L15) — Defines or implements FalconModel at L15, set_gguf_parameters at L18.
- [ ] [conversion/falcon_h1.py:L16](../../../../OSS/llama.cpp/conversion/falcon_h1.py#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/falcon_h1.py#L16) — Defines or implements FalconH1Model at L16, __init__ at L19.
- [ ] [conversion/fish_s2.py:L21](../../../../OSS/llama.cpp/conversion/fish_s2.py#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/fish_s2.py#L21) — Defines or implements _load_hparams at L21, FishS2TextModel at L42.
- [ ] [conversion/flint.py:L9](../../../../OSS/llama.cpp/conversion/flint.py#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/flint.py#L9) — Defines or implements FlintModel at L9, set_gguf_parameters at L12.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
