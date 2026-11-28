# Diffusion tests: unit/quant

**Scope:** python/sglang/multimodal_gen/test/unit/quant · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_quanto_int8.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_quanto_int8.py#L20-L44) | .py | defines: _save_quanto_checkpoint, test_quanto_checkpoint_drives_native_linear_end_to_end, test_quanto_checkpoint_rejects_activation_quantization, test_quanto_weight_only_auxiliary_scales_mu… |
| [python/sglang/multimodal_gen/test/unit/test_transformer_quant.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_transformer_quant.py#L24-L48) | .py | doc: This unittest is introduced in #22360, preventing duplicate transformer safetensors variants being loaded together defines: _MalformedJSON, _Allow, _loads, _FakeFluxTransformer, _FakeQ… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
