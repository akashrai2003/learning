# Conversion Scripts T Z

This module prepares or reads GGUF model data. Conversion maps source config and tensors into metadata, names, dimensions, and encoded blocks; the runtime loader consumes those contracts. Follow one tensor from framework mapping through serialization and the corresponding C++ expectation.

**Scope:** 15 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [conversion/t5.py:L20](../../../../OSS/llama.cpp/conversion/t5.py#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/t5.py#L20) — Defines or implements T5Model at L20, __init__ at L23.
- [ ] [conversion/talkie.py:L15](../../../../OSS/llama.cpp/conversion/talkie.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/talkie.py#L15) — Defines or implements TalkieModel at L15, set_gguf_parameters at L18.
- [ ] [conversion/tiny_voca.py:L78](../../../../OSS/llama.cpp/conversion/tiny_voca.py#L78) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/tiny_voca.py#L78) — Defines or implements _is_tiny_voca_checkpoint at L78, _load_tiny_voca_hparams at L87.
- [ ] [conversion/ultravox.py:L14](../../../../OSS/llama.cpp/conversion/ultravox.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/ultravox.py#L14) — Defines or implements UltravoxModel at L14, __init__ at L17.
- [ ] [conversion/vibevoice_asr.py:L32](../../../../OSS/llama.cpp/conversion/vibevoice_asr.py#L32) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/vibevoice_asr.py#L32) — Defines or implements VibeVoiceAsrModel at L32, set_vocab at L35.
- [ ] [conversion/vllm_d3.py:L12](../../../../OSS/llama.cpp/conversion/vllm_d3.py#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/vllm_d3.py#L12) — Defines or implements _is_vllm_d3_checkpoint at L12, _load_vllm_d3_hparams at L20.
- [ ] [conversion/vllm_decision2.py:L15](../../../../OSS/llama.cpp/conversion/vllm_decision2.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/vllm_decision2.py#L15) — Defines or implements _is_vllm_decision2_checkpoint at L15, _load_vllm_decision2_hparams at L23.
- [ ] [conversion/voxcpm.py:L22](../../../../OSS/llama.cpp/conversion/voxcpm.py#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/voxcpm.py#L22) — Defines or implements _load_config at L22, _is_voxcpm2_checkpoint at L31.
- [ ] [conversion/wavtokenizer.py:L13](../../../../OSS/llama.cpp/conversion/wavtokenizer.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/wavtokenizer.py#L13) — Defines or implements WavTokenizerDecModel at L13, filter_tensors at L17.
- [ ] [conversion/xing.py:L14](../../../../OSS/llama.cpp/conversion/xing.py#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/xing.py#L14) — Defines or implements Xing4_0Model at L14, __init__ at L33.
- [ ] [conversion/xverse.py:L15](../../../../OSS/llama.cpp/conversion/xverse.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/xverse.py#L15) — Defines or implements XverseModel at L15, set_vocab at L18.
- [ ] [conversion/youtuvl.py:L13](../../../../OSS/llama.cpp/conversion/youtuvl.py#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/youtuvl.py#L13) — Defines or implements YoutuVLVisionModel at L13, __init__ at L14.
- [ ] [conversion/yue2.py:L50](../../../../OSS/llama.cpp/conversion/yue2.py#L50) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/yue2.py#L50) — Defines or implements _is_nar_tensor at L50, YuE2TextModel at L55.
- [ ] [conversion/zaya1.py:L17](../../../../OSS/llama.cpp/conversion/zaya1.py#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/zaya1.py#L17) — Defines or implements ZayaModel at L17, __init__ at L39.
- [ ] [conversion/zonos3.py:L43](../../../../OSS/llama.cpp/conversion/zonos3.py#L43) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/conversion/zonos3.py#L43) — Defines or implements _round_up at L43, _load_params at L47.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
