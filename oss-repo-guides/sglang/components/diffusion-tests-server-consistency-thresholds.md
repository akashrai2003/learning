# Diffusion tests: server/consistency thresholds

**Scope:** python/sglang/multimodal_gen/test/server/consistency_thresholds · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/server/consistency_thresholds/5090.json :L1-L10](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/consistency_thresholds/5090.json#L1-L10) | .json | JSON keys: cases |
| [python/sglang/multimodal_gen/test/server/consistency_thresholds/b200.json :L1-L3](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/consistency_thresholds/b200.json#L1-L3) | .json | JSON keys: cases |
| [python/sglang/multimodal_gen/test/server/consistency_thresholds/h100.json :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/consistency_thresholds/h100.json#L1-L25) | .json | JSON keys: _comment, cases, default_clip_threshold_image, default_clip_threshold_video, default_ssim_threshold_image, default_psnr_threshold_image, default_mean_abs_diff_threshold_image, de… |
| [python/sglang/multimodal_gen/test/server/consistency_thresholds/intel_xpu_b60.json :L1-L17](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/consistency_thresholds/intel_xpu_b60.json#L1-L17) | .json | JSON keys: _comment, cases |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
