# Diffusion tests: unit/vae

**Scope:** python/sglang/multimodal_gen/test/unit/vae · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_vae_decoder_store.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_decoder_store.py#L20-L44) | .py | doc: The decode-dtype weights live in a file-backed mapping, not anonymous memory. defines: _TinyVAE, _server_args, _env, test_the_cast_weights_end_up_file_backed, test_a_second_start_adopt… |
| [python/sglang/multimodal_gen/test/unit/test_vae_fast_path_gate.py :L10-L21](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_fast_path_gate.py#L10-L21) | .py | defines: test_vae_fast_path_gate_is_decode_scoped_and_nestable |
| [python/sglang/multimodal_gen/test/unit/test_vae_resample.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_resample.py#L15-L39) | .py | defines: test_resample_layout_and_causal_crop |
| [python/sglang/multimodal_gen/test/unit/test_vae_tiled_decode_groups.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_tiled_decode_groups.py#L17-L41) | .py | doc: ParallelTiledVAE tiling: SP-group communication under TP x SP, seam blending. defines: _IdentityVAE, _decode_in_sp_group, test_tiled_decode_uses_its_sp_group, _scale, _blend_per_slice,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
