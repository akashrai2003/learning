# Registered tests: kernels/benchmark/diffusion

**Scope:** test/registered/kernels/benchmark/diffusion · **Tracked files:** 18 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/diffusion/bench_causal_conv3d_cat_pad.py :L27-L51](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_causal_conv3d_cat_pad.py#L27-L51) | .py | defines: Case, make_inputs, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_cosmos3_edge_fusions.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_cosmos3_edge_fusions.py#L19-L43) | .py | defines: eager_relu2, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_flux2_fp8_norm_quant.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_flux2_fp8_norm_quant.py#L23-L47) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_flux2_token_cat_fp8.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_flux2_token_cat_fp8.py#L15-L39) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_fp8_rowwise.py :L17-L30](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_fp8_rowwise.py#L17-L30) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_group_norm_silu.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_group_norm_silu.py#L30-L54) | .py | defines: Case, dtype_from_name, dtype_name, parse_dtypes, parse_cases, tolerance, native_group_norm_silu, make_inputs … |
| [test/registered/kernels/benchmark/diffusion/bench_helios_qk_rope.py :L14-L38](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_helios_qk_rope.py#L14-L38) | .py | defines: _split, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_interleaved_rope_fp64.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_interleaved_rope_fp64.py#L15-L39) | .py | defines: Case, eager_interleaved_rope, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_ltx25_decoder_rope.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_ltx25_decoder_rope.py#L15-L39) | .py | defines: Case, make_tables, eager_rope, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_qknorm_rope.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_qknorm_rope.py#L25-L49) | .py | defines: CaseSpec, create_cos_sin_cache, make_inputs, clone_inputs, split_qknorm_rope, fused_qknorm_rope, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_qwen_image_modulation.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_qwen_image_modulation.py#L38-L62) | .py | defines: _make_common_inputs, _apply_select01_modulation, bench_norm_out, bench_layernorm_scale_shift_gate_select01, bench_residual_layernorm_scale_shift_gate_select01 |
| [test/registered/kernels/benchmark/diffusion/bench_qwen_image_norm_fp8_quant.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_qwen_image_norm_fp8_quant.py#L28-L52) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_residual_gate_add.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_residual_gate_add.py#L18-L42) | .py | defines: Workload, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_scale_shift_4d.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_scale_shift_4d.py#L19-L43) | .py | defines: Workload, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_timestep_embedding.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_timestep_embedding.py#L23-L47) | .py | doc: CUDA vs eager-diffusers timing for the sinusoidal timestep embedding. defines: _reference, _time_ms, main |
| [test/registered/kernels/benchmark/diffusion/bench_varlen_segmented_pack.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_varlen_segmented_pack.py#L15-L39) | .py | defines: _materialized_pack, _segmented_pack, benchmark |
| [test/registered/kernels/benchmark/diffusion/bench_vdn_delta_factors.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/bench_vdn_delta_factors.py#L19-L43) | .py | doc: ``vdn_delta_factors`` (fused inverse + products) vs the eager Cholesky chain it replaces. defines: eager_delta_factors, _inputs, benchmark |
| [test/registered/kernels/benchmark/diffusion/diffusion_nvfp4_shapes.json :L1-L25](../../../../OSS/sglang/test/registered/kernels/benchmark/diffusion/diffusion_nvfp4_shapes.json#L1-L25) | .json | JSON keys: flux, flux2, helios, hunyuanvideo, ltx, mova-720p, qwen, qwen-edit, wan-i2v, wan-t2v, wan-ti2v, zimage |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
