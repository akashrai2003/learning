# Manual tests: models

**Scope:** test/manual/models · **Tracked files:** 17 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 17 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/models/test_clip_models.py :L31-L55](../../../../OSS/sglang/test/manual/models/test_clip_models.py#L31-L55) | .py | defines: TestClipModels |
| [test/manual/models/test_ernie45_vl_visual_mask.py :L18-L42](../../../../OSS/sglang/test/manual/models/test_ernie45_vl_visual_mask.py#L18-L42) | .py | doc: Ernie4.5-VL forward must route every image and video token to the vision experts. defines: _make_model, _make_forward_batch, _mask_passed_to_language_model, TestErnie45VLVisualTokenMask |
| [test/manual/models/test_falcon_h1_models.py :L13-L37](../../../../OSS/sglang/test/manual/models/test_falcon_h1_models.py#L13-L37) | .py | defines: TestFalconH1, TestFalconH1TP4, TestFalconH1NoGatedRMS, TestFalconH1NoGatedTP4 |
| [test/manual/models/test_gme_qwen_models.py :L34-L58](../../../../OSS/sglang/test/manual/models/test_gme_qwen_models.py#L34-L58) | .py | defines: TestQmeQwenModels |
| [test/manual/models/test_granite_moe_hybrid.py :L11-L33](../../../../OSS/sglang/test/manual/models/test_granite_moe_hybrid.py#L11-L33) | .py | defines: TestGraniteMoeHybrid, TestGraniteMoeHybridExtraBuffer |
| [test/manual/models/test_grok_models.py :L14-L38](../../../../OSS/sglang/test/manual/models/test_grok_models.py#L14-L38) | .py | defines: TestGrok |
| [test/manual/models/test_inkling_unified_parity.py :L34-L58](../../../../OSS/sglang/test/manual/models/test_inkling_unified_parity.py#L34-L58) | .py | doc: Greedy logprob parity for Inkling: unified tri-pool vs static pools. defines: _static_args, TestInklingUnifiedVsStaticParity |
| [test/manual/models/test_kimi_k2_models.py :L18-L42](../../../../OSS/sglang/test/manual/models/test_kimi_k2_models.py#L18-L42) | .py | defines: TestKimiK2Thinking |
| [test/manual/models/test_llama4_models.py :L22-L46](../../../../OSS/sglang/test/manual/models/test_llama4_models.py#L22-L46) | .py | defines: TestLlama4 |
| [test/manual/models/test_mistral_large3_basic.py :L20-L44](../../../../OSS/sglang/test/manual/models/test_mistral_large3_basic.py#L20-L44) | .py | defines: TestMistralLarge3Basic |
| [test/manual/models/test_mtp_models.py :L14-L38](../../../../OSS/sglang/test/manual/models/test_mtp_models.py#L14-L38) | .py | defines: TestMiMoMTP |
| [test/manual/models/test_nvidia_nemotron_nano_v2.py :L12-L36](../../../../OSS/sglang/test/manual/models/test_nvidia_nemotron_nano_v2.py#L12-L36) | .py | defines: TestNvidiaNemotronNanoV2BF16, TestNvidiaNemotronNanoV2BF16PP, TestNvidiaNemotronNanoV2BF16ExtraBuffer, TestNvidiaNemotronNanoV2FP8, TestNvidiaNemotronNanoV2NVFP4, TestNvidiaNemotro… |
| [test/manual/models/test_nvidia_nemotron_nano_v2_vl.py :L15-L30](../../../../OSS/sglang/test/manual/models/test_nvidia_nemotron_nano_v2_vl.py#L15-L30) | .py | defines: TestNvidiaNemotronNanoV2VLTextOnly, TestNvidiaNemotronNanoV2VLMMMU |
| [test/manual/models/test_qwen3_asr.py :L96-L120](../../../../OSS/sglang/test/manual/models/test_qwen3_asr.py#L96-L120) | .py | doc: Test Qwen3-ASR model support in SGLang. defines: _normalize_for_wer, _wer, download_audio, _pcm16_from_audio_bytes, _stream_websocket_async, TestQwen3ASRTranscription |
| [test/manual/models/test_qwen_models.py :L16-L40](../../../../OSS/sglang/test/manual/models/test_qwen_models.py#L16-L40) | .py | defines: TestQwen2, TestQwen2FP8 |
| [test/manual/models/test_transformers_collect_mm_kwargs.py :L15-L39](../../../../OSS/sglang/test/manual/models/test_transformers_collect_mm_kwargs.py#L15-L39) | .py | doc: Unit tests for MultiModalMixin._collect_mm_kwargs' handling of 5D defines: _make_item, _make_mm_input, _make_forward_batch, _make_self, TestCollectMmKwargs5DPadding |
| [test/manual/models/test_unsloth_models.py :L14-L38](../../../../OSS/sglang/test/manual/models/test_unsloth_models.py#L14-L38) | .py | defines: TestUnslothPhi4, TestUnslothPhi4Bnb4bit, TestUnslothPhi4UnslothBnb4bit, TestUnslothPhi4MiniInstruct, TestUnslothPhi4MiniBnb4bit, TestUnslothPhi4MiniUnslothBnb4bit |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
