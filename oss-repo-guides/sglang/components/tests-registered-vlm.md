# Registered tests: vlm

**Scope:** test/registered/vlm · **Tracked files:** 13 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/vlm/test_encoder_dp.py :L20-L44](../../../../OSS/sglang/test/registered/vlm/test_encoder_dp.py#L20-L44) | .py | defines: TestVLMEncoderDP |
| [test/registered/vlm/test_paddleocr_vl_server.py :L24-L48](../../../../OSS/sglang/test/registered/vlm/test_paddleocr_vl_server.py#L24-L48) | .py | doc: End-to-end OpenAI-API coverage for PaddleOCR-VL. defines: TestPaddleOCRVLServer |
| [test/registered/vlm/test_rust_native_mm_e2e.py :L34-L58](../../../../OSS/sglang/test/registered/vlm/test_rust_native_mm_e2e.py#L34-L58) | .py | doc: E2E: Rust tokenizer-manager native multimodal path (``SGLANG_RUST_SERVER=1``). defines: chat_prompt, solid_image_data_url, TestRustServerMm |
| [test/registered/vlm/test_rust_native_mm_mmmu.py :L45-L69](../../../../OSS/sglang/test/registered/vlm/test_rust_native_mm_mmmu.py#L45-L69) | .py | doc: MMMU accuracy gate for the Rust tokenizer manager's multimodal path. defines: QwenGenerateVisionSampler, TestRustMmMMMU |
| [test/registered/vlm/test_token_id_retokenize_e2e.py :L52-L76](../../../../OSS/sglang/test/registered/vlm/test_token_id_retokenize_e2e.py#L52-L76) | .py | doc: E2E test for SGLANG_MM_AVOID_RETOKENIZE on the pre-tokenized VLM path. defines: _data_uri, _build_drift_prompt, _prompt_tokens, TestQwenVLTokenIdRetokenize |
| [test/registered/vlm/test_unlimited_ocr_server.py :L14-L38](../../../../OSS/sglang/test/registered/vlm/test_unlimited_ocr_server.py#L14-L38) | .py | defines: TestUnlimitedOCRServer |
| [test/registered/vlm/test_unlimited_ocr_v2_server.py :L18-L42](../../../../OSS/sglang/test/registered/vlm/test_unlimited_ocr_v2_server.py#L18-L42) | .py | defines: _font, _image_part, _ocr_image, _document_page, _document_content, TestUnlimitedOCRV2Server |
| [test/registered/vlm/test_video_utils.py :L12-L36](../../../../OSS/sglang/test/registered/vlm/test_video_utils.py#L12-L36) | .py | defines: DummyVideo, Case, test_sample_video_frames_lengths |
| [test/registered/vlm/test_vision_chunked_prefill.py :L40-L64](../../../../OSS/sglang/test/registered/vlm/test_vision_chunked_prefill.py#L40-L64) | .py | defines: TestVisionChunkedPrefill |
| [test/registered/vlm/test_vision_openai_server_a.py :L54-L78](../../../../OSS/sglang/test/registered/vlm/test_vision_openai_server_a.py#L54-L78) | .py | doc: Usage: defines: _make_grounding_image, TestLlavaServer, TestLfm2VlServer, TestQwen25VLServer, TestQwen3VLServer, TestQwen2VLContextLengthServer, TestInternVL25Server, TestMiniCPMV4Serv… |
| [test/registered/vlm/test_vision_openai_server_extra.py :L12-L36](../../../../OSS/sglang/test/registered/vlm/test_vision_openai_server_extra.py#L12-L36) | .py | doc: Label-gated vision/omni server launches too expensive for the per-commit defines: TestQwen3OmniServer, TestQwen3OmniPrefixCacheServer |
| [test/registered/vlm/test_vlm_input_format.py :L53-L77](../../../../OSS/sglang/test/registered/vlm/test_vlm_input_format.py#L53-L77) | .py | defines: VLMInputTestBase, TestQwenVLUnderstandsImage, TestGemmaUnderstandsImage, TestKimiVLImageUnderstandsImage, TestInternVLUnderstandsImage, TestMiniCPMVUnderstandsImage |
| [test/registered/vlm/test_vlm_tp4.py :L25-L49](../../../../OSS/sglang/test/registered/vlm/test_vlm_tp4.py#L25-L49) | .py | doc: VLM TP=4 per-commit test using Qwen3.5-27B with MMMU evaluation. defines: TestVLMTP4 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
