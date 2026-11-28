# Kernel package: kda_kernels

**Scope:** python/sglang/kernels/kda_kernels · **Tracked files:** 30 · **Revision:** 0d311f2508d8

Kernel registry, architecture, numeric and plugin support defines dispatch and compatibility for SRT callers.

## How the files collaborate

The control plane connects operation specifications and capability checks to backend selection and call logging. Trace a real SRT caller through the selector to an implementation and verify that optional imports and unsupported-device errors remain lazy and actionable.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 30 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/kda_kernels/.clang-format :L1-L25](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/.clang-format#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/kda_kernels/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/README.md#L1-L25) | .md | Headings: Kernel Design Agent kernels |
| [python/sglang/kernels/kda_kernels/__init__.py :L15-L20](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/__init__.py#L15-L20) | .py | doc: Implementation home for kernels produced by Kernel Design Agents. defines: _cuda_source |
| [python/sglang/kernels/kda_kernels/causal_conv3d_cat_pad_jit.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/causal_conv3d_cat_pad_jit.py#L19-L43) | .py | defines: _jit_causal_conv3d_cat_pad_module, _causal_conv3d_cat_pad_fake_impl, _causal_conv3d_cat_pad_custom_op, fused_causal_conv3d_cat_pad_cuda, can_use_fused_causal_conv3d_cat_pad_cuda |
| [python/sglang/kernels/kda_kernels/csrc/attention/kda_decode_gfx950.cu :L32-L56](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/attention/kda_decode_gfx950.cu#L32-L56) | .cu | Native symbols: bf2f, f2bf, round_bf16, sigmoid, dot4, dpp, sum8, sum16 |
| [python/sglang/kernels/kda_kernels/csrc/attention/kda_prefill_gfx950.cu :L96-L120](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/attention/kda_prefill_gfx950.cu#L96-L120) | .cu | Native symbols: IntraItem, IntraRaw, RecurPF, StageP1, StageRoll, StageNone, RecurSeq, GrpPF |
| [python/sglang/kernels/kda_kernels/csrc/diffusion/causal_conv3d_cat_pad.cuh :L30-L54](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/diffusion/causal_conv3d_cat_pad.cuh#L30-L54) | .cuh | Native symbols: CausalConv3dCatPadKernel, __launch_bounds__, launch_cat_pad_flat |
| [python/sglang/kernels/kda_kernels/csrc/diffusion/flux2_qkv_epilogue.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/diffusion/flux2_qkv_epilogue.cuh#L24-L48) | .cuh | Native symbols: Params, Flux2QKVEpilogueKernel, flux2_qkv_epilogue_kernel |
| [python/sglang/kernels/kda_kernels/csrc/diffusion/ltx2_qknorm_split_rope.cuh :L37-L61](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/diffusion/ltx2_qknorm_split_rope.cuh#L37-L61) | .cuh | Native symbols: LTX2QKNormSplitRopeKernel, ltx2_qknorm_split_rope_kernel |
| [python/sglang/kernels/kda_kernels/csrc/diffusion/ltx2_qknorm_split_rope_sm90.cuh :L41-L65](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/diffusion/ltx2_qknorm_split_rope_sm90.cuh#L41-L65) | .cuh | Native symbols: LTX2QKNormSplitRopeKernel, ltx2_qknorm_split_rope_kernel, ltx2_qknorm_split_rope_kernel_vec, ltx2_qknorm_split_rope_fused_kernel, ltx2_qknorm_split_rope_fused_kernel_vec |
| [python/sglang/kernels/kda_kernels/csrc/diffusion/norm_scale_shift.cuh :L48-L72](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/diffusion/norm_scale_shift.cuh#L48-L72) | .cuh | Native symbols: NormScaleShiftParams, NormScaleShiftKernel, ScaleResidualNormScaleShiftKernel, NormScaleShiftFp8Kernel, ScaleResidualNormScaleShiftFp8Kernel, BiasScaleResidualNormScaleShift… |
| [python/sglang/kernels/kda_kernels/csrc/diffusion/residual_gate_add.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/diffusion/residual_gate_add.cuh#L29-L53) | .cuh | Native symbols: class, ResidualGateAddKernel, residual_gate_add_vec_kernel, residual_gate_add_broadcast_kernel, residual_gate_add_scalar_kernel |
| [python/sglang/kernels/kda_kernels/csrc/gemm/sm120_fp8_skinny_gemm.cuh :L101-L125](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/csrc/gemm/sm120_fp8_skinny_gemm.cuh#L101-L125) | .cuh | Native symbols: OneScaleLinearCombination, Params, Fp8Gemm, CollectiveMainloop, KdaSm120Fp8SkinnyGemm, run, launch_gemm |
| [python/sglang/kernels/kda_kernels/flux2_qkv_epilogue_jit.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/flux2_qkv_epilogue_jit.py#L20-L44) | .py | defines: flux2_qkv_epilogue_module, _qkv_tensor, try_fused_flux2_qkv_epilogue |
| [python/sglang/kernels/kda_kernels/flux2_token_cat_fp8_triton.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/flux2_token_cat_fp8_triton.py#L20-L44) | .py | defines: _token_cat_fp8_kernel, try_flux2_token_cat_fp8 |
| [python/sglang/kernels/kda_kernels/kda_decode_gfx950.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/kda_decode_gfx950.py#L19-L43) | .py | doc: HIP Kimi-K3 fused Kimi Delta Attention decode for gfx950 (MI350X / MI355X). defines: load_ext, kda_decode_gfx950 |
| [python/sglang/kernels/kda_kernels/kda_prefill_gfx950.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/kda_prefill_gfx950.py#L19-L43) | .py | doc: HIP Kimi Delta Attention chunked prefill for gfx950 (MI350X / MI355X). defines: _load, kda_prefill_gfx950, ensure_loaded |
| [python/sglang/kernels/kda_kernels/layernorm_modulate_triton.py :L64-L88](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/layernorm_modulate_triton.py#L64-L88) | .py | doc: Fused LayerNorm + adaLN modulate Triton kernels for bf16 activations. defines: _rcp4, _welford_push, _welford_combine, _split_halves, _fold_halves, _fold_tree_32, _push_vec4, _layernor… |
| [python/sglang/kernels/kda_kernels/ltx2_qknorm_split_rope_jit.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/ltx2_qknorm_split_rope_jit.py#L17-L41) | .py | defines: _jit_ltx2_qknorm_split_rope_module, _fake_impl, _ltx2_qknorm_split_rope_custom_op, _supported_side, _is_sm100_or_newer, _is_sm90, can_use_ltx2_qknorm_split_rope_cuda, ltx2_qknorm_s… |
| [python/sglang/kernels/kda_kernels/norm_scale_shift_jit.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/norm_scale_shift_jit.py#L19-L43) | .py | defines: _aligned, _blackwell_or_newer, _sm103, _blackwell_sm10x, _nss_activation, _row_bf16, norm_scale_shift_module, norm_scale_shift_nvfp4_module … |
| [python/sglang/kernels/kda_kernels/qwen38_qsa_sm121/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/qwen38_qsa_sm121/README.md#L1-L25) | .md | Headings: Qwen3.8 QSA packed-varlen decode for SM121 |
| [python/sglang/kernels/kda_kernels/qwen38_qsa_sm121/__init__.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/qwen38_qsa_sm121/__init__.py#L19-L43) | .py | defines: can_use_qwen38_qsa_sm121, qwen38_qsa_sm121 |
| [python/sglang/kernels/kda_kernels/qwen38_qsa_sm121/kernel.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/qwen38_qsa_sm121/kernel.py#L13-L37) | .py | doc: Shape-specialized Qwen3.8 packed QSA decode kernel for SM121. defines: _qsa_split_kernel, _get_scratch, qwen38_qsa_sm121 |
| [python/sglang/kernels/kda_kernels/qwen3x_nvfp4_gemm.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/qwen3x_nvfp4_gemm.py#L26-L50) | .py | doc: Lazy dispatch gate for the KDA Qwen3.x SM120 NVFP4 GEMM. defines: _has_runtime, _supports, try_qwen3x_nvfp4_gemm |
| [python/sglang/kernels/kda_kernels/qwen3x_nvfp4_gemm_sm120.py :L57-L81](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/qwen3x_nvfp4_gemm_sm120.py#L57-L81) | .py | defines: _ceil_div, sm120_make_smem_layout_sfa, sm120_make_smem_layout_sfb, _make_evict_first_policy, _make_evict_last_policy, _convert_layout_acc_mn, _reshape_acc_to_mn, _Qwen3xNvfp4Sm120K… |
| [python/sglang/kernels/kda_kernels/residual_gate_add_jit.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/residual_gate_add_jit.py#L26-L50) | .py | defines: _jit_residual_gate_add_module, _fake_impl, _residual_gate_add_cuda_impl, _round16_f32, _rga_transposed, _residual_gate_add_transposed, _residual_gate_add_custom_op, _launch … |
| [python/sglang/kernels/kda_kernels/sana_depthwise_glu_triton.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/sana_depthwise_glu_triton.py#L12-L36) | .py | doc: Channels-last BF16 depthwise convolution with rounded bias and GLU. defines: _depthwise_glu_kernel, fused_depthwise_conv3x3_bias_glu |
| [python/sglang/kernels/kda_kernels/silu_temporal_pad.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/silu_temporal_pad.py#L11-L35) | .py | doc: SiLU, BTCHW-to-BCTHW layout, spatial reflection and causal padding. defines: _silu_temporal_pad, fused_silu_temporal_pad |
| [python/sglang/kernels/kda_kernels/sm120_fp8.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/sm120_fp8.py#L35-L59) | .py | doc: Adaptive SM12x dispatch for small-M static per-tensor FP8 linear. defines: _device_capability, _has_kda_runtime, _supports_common, try_sm120_fp8_linear |
| [python/sglang/kernels/kda_kernels/sm120_fp8_skinny_gemm_sm120.py :L49-L73](../../../../OSS/sglang/python/sglang/kernels/kda_kernels/sm120_fp8_skinny_gemm_sm120.py#L49-L73) | .py | defines: _jit_sm120_fp8_skinny_module, _run_sm120_fp8_skinny_gemm_quantized |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
