# Diffusion tests: unit/offload

**Scope:** python/sglang/multimodal_gen/test/unit/offload · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_compile_offload_keeps_explicit_layerwise.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_compile_offload_keeps_explicit_layerwise.py#L12-L36) | .py | doc: Compile warmup must not clear a layerwise DiT the user asked to keep. defines: _OffloadModule, TestCompileWarmupKeepsExplicitLayerwise |
| [python/sglang/multimodal_gen/test/unit/test_gemma4_unified_layerwise_offload.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_gemma4_unified_layerwise_offload.py#L25-L49) | .py | doc: The Gemma-4-Unified encoder (LTX-2.5) matches transformers and is layerwise-offloadable. defines: _tiny_model, _encode, _native_model, test_native_encoder_matches_transformers_bit_for_… |
| [python/sglang/multimodal_gen/test/unit/test_layerwise_offload.py :L64-L88](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_layerwise_offload.py#L64-L88) | .py | defines: _FakeStream, _FakeEvent, _FakeDeviceModule, _DummyBlock, _DummyModel, _NestedDummyModel, _NestedSameNamedBlocksModel, _SharedBuffer … |
| [python/sglang/multimodal_gen/test/unit/test_modelopt_fp8_layerwise_offload_load.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_modelopt_fp8_layerwise_offload_load.py#L30-L54) | .py | doc: Serialized ModelOpt FP8 checkpoints must postprocess correctly even when defines: _FusedFp8Model, _make_serialized_fp8_checkpoint, TestModelOptFp8LayerwiseOffloadLoad |
| [python/sglang/multimodal_gen/test/unit/test_offload_during_compile.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_offload_during_compile.py#L16-L40) | .py | doc: Leaving the offload-during-compile warmup must not keep its graph breaks. defines: _Block, _DiT, _offload_hook, TestOffloadDuringCompile |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
