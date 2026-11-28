# Diffusion tests: unit/model-krea

**Scope:** python/sglang/multimodal_gen/test/unit/model-krea · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_krea2.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_krea2.py#L14-L38) | .py | defines: _server_args, _build_image_sampling, _assert_patchifiable, test_http_size_aligns_to_the_patch_grid, test_warmup_resolution_aligns_to_the_patch_grid |
| [python/sglang/multimodal_gen/test/unit/test_krea2_fp8.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_krea2_fp8.py#L19-L43) | .py | defines: test_krea2_online_fp8_quantizes_transformer_linears, test_only_ragged_prompts_carry_a_key_mask |
| [python/sglang/multimodal_gen/test/unit/test_krea2_multi_output.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_krea2_multi_output.py#L17-L41) | .py | defines: _encode, _before_denoising, test_two_outputs_per_prompt_prepare_one_row_per_output |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
