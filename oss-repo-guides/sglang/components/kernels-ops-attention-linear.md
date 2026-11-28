# Kernel operation wrappers: attention/linear

**Scope:** python/sglang/kernels/ops/attention/linear · **Tracked files:** 28 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 28 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/linear/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/__init__.py#L1-L1) | .py | doc: Linear-attention kernels (RFC #29630, Phase 2.5). |
| [python/sglang/kernels/ops/attention/linear/fused_gdn_gating.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/fused_gdn_gating.py#L9-L33) | .py | defines: _gdn_gating_values, fused_gdn_gating_kernel, fused_gdn_gating |
| [python/sglang/kernels/ops/attention/linear/fused_kda_conv_recurrent_verify.py :L51-L75](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/fused_kda_conv_recurrent_verify.py#L51-L75) | .py | doc: Fused KDA chain-verify kernel: causal-conv1d update + sigmoid-gating delta rule. defines: _conv_product, fused_kda_conv_gating_verify_kernel, fused_kda_conv_gating_verify |
| [python/sglang/kernels/ops/attention/linear/fused_recurrent_linear_replayssm.py :L61-L85](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/fused_recurrent_linear_replayssm.py#L61-L85) | .py | defines: fused_recurrent_linear_replayssm_decode_kernel, fused_recurrent_linear_replayssm_decode |
| [python/sglang/kernels/ops/attention/linear/fused_sigmoid_gating_recurrent.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/fused_sigmoid_gating_recurrent.py#L28-L52) | .py | defines: _select_recurrent_launch_config, _sm_count, _select_bv, _ex2_approx_ftz_f32, _lg2_approx_ftz_f32, _cutedsl_exp, _cutedsl_qk_sum_squares, fused_sigmoid_gating_delta_rule_update_kern… |
| [python/sglang/kernels/ops/attention/linear/gdn_blackwell/__init__.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/gdn_blackwell/__init__.py#L21-L45) | .py | defines: PrepMetaKernel, _upper_bound_chunks, prepare_metadata_cutedsl, chunk_gated_delta_rule_cutedsl |
| [python/sglang/kernels/ops/attention/linear/gdn_blackwell/kernel_h.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/gdn_blackwell/kernel_h.py#L26-L50) | .py | defines: Sm100ChunkHKernel, h_cutedsl |
| [python/sglang/kernels/ops/attention/linear/gdn_blackwell/kernel_kkt_inv_uw.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/gdn_blackwell/kernel_kkt_inv_uw.py#L26-L50) | .py | defines: Sm100ChunkUWKernel, kkt_inv_uw_cutedsl |
| [python/sglang/kernels/ops/attention/linear/gdn_blackwell/kernel_o.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/gdn_blackwell/kernel_o.py#L26-L50) | .py | defines: Sm100ChunkOKernel, o_cutedsl |
| [python/sglang/kernels/ops/attention/linear/gdn_replayssm_spec_decode.py :L53-L77](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/gdn_replayssm_spec_decode.py#L53-L77) | .py | doc: ReplaySSM speculative-decode verify kernel for GDN (Gated DeltaNet). defines: gdn_replayssm_spec_circular_kernel, gdn_replayssm_exact_fold_kernel, gdn_replayssm_compact_commit_kernel, … |
| [python/sglang/kernels/ops/attention/linear/gdn_replayssm_spec_fold.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/gdn_replayssm_spec_fold.py#L19-L43) | .py | doc: GDN ReplaySSM fold-every-commit: replay the ring-written raw inputs of the defines: gdn_replayssm_exact_fold_kernel, commit_gdn_replayssm_fold_all_layers, commit_gdn_replayssm_fold_aft… |
| [python/sglang/kernels/ops/attention/linear/kda_blackwell/__init__.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_blackwell/__init__.py#L20-L44) | .py | defines: prepare_metadata, _kda_workspace, chunk_kda_cutedsl |
| [python/sglang/kernels/ops/attention/linear/kda_blackwell/kernel_h.py :L42-L66](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_blackwell/kernel_h.py#L42-L66) | .py | defines: Sm100KdaChunkHKernel, kda_h_cutedsl |
| [python/sglang/kernels/ops/attention/linear/kda_blackwell/kernel_kkt_inv_uw.py :L41-L65](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_blackwell/kernel_kkt_inv_uw.py#L41-L65) | .py | defines: Sm100KdaChunkUWKernel, kkt_inv_uw_cutedsl |
| [python/sglang/kernels/ops/attention/linear/kda_blackwell/kernel_o.py :L41-L65](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_blackwell/kernel_o.py#L41-L65) | .py | defines: Sm100KdaChunkOKernel, kda_o_cutedsl |
| [python/sglang/kernels/ops/attention/linear/kda_blackwell/prologue.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_blackwell/prologue.py#L21-L45) | .py | defines: _kda_prologue_kernel, kda_prologue |
| [python/sglang/kernels/ops/attention/linear/kda_gfx950_prefill.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_gfx950_prefill.py#L24-L48) | .py | doc: HIP Kimi Delta Attention chunked prefill for gfx950 (MI350X / MI355X). defines: available, extend, preload |
| [python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/Akk_inverse_lower_triangle_bf16.py :L58-L82](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/Akk_inverse_lower_triangle_bf16.py#L58-L82) | .py | doc: Akk 64×64 Lower Triangular Block Inversion — Full BF16. defines: mma_bf16_m16n8k16, _movmatrix_trans, _pack_bf16x2, _mask_packed_ltri, _unpack_bf16x2_lo, _unpack_bf16x2_hi, _invert_dia… |
| [python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/__init__.py :L1-L9](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/__init__.py#L1-L9) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/chunk_fwd.py :L48-L72](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/chunk_fwd.py#L48-L72) | .py | doc: KDA Chunk Forward — FLA-Compatible Interface defines: _ct, _get_eqlen_dummies, _cute_int_type, _tkey, _ct_cached, _get_dt_bias_ct, _get_empty_bias_ct, _get_k4_varlen_cu_co … |
| [python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/fuse_k4_only_persistent.py :L70-L94](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/fuse_k4_only_persistent.py#L70-L94) | .py | doc: K4-only fused KDA kernel: persistent variant with varlen support. defines: transform_partitioned_tensor_layout, k4_persistent_kernel, make_host_fn, _compile |
| [python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/fuse_kernel123_persistent.py :L118-L142](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_nvidia_prefill/fuse_kernel123_persistent.py#L118-L142) | .py | doc: Persistent Fused K1+K2+K3 Kernel for KDA. defines: k1_internal_barrier, pack_bf16x2_f32, mma_bf16_m16n8k16, fast_rcp, opaque_zero_from_work_id, fused_kernel123, make_host_function |
| [python/sglang/kernels/ops/attention/linear/kda_ptx_prefill/__init__.py :L33-L57](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_ptx_prefill/__init__.py#L33-L57) | .py | doc: Hand-written PTX/tcgen05 KDA chunked-prefill kernel (sm_100a / sm_103a). defines: load_ext, chunk_kda_fwd |
| [python/sglang/kernels/ops/attention/linear/kda_replayssm_spec_decode.py :L44-L68](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_replayssm_spec_decode.py#L44-L68) | .py | doc: ReplaySSM speculative-decode state commit for KDA (Kimi Delta Attention). defines: kda_replayssm_exact_fold_kernel, commit_kda_replayssm_spec, commit_kda_replayssm_spec_all_layers, com… |
| [python/sglang/kernels/ops/attention/linear/kda_verify_gfx950.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/kda_verify_gfx950.py#L20-L44) | .py | doc: Fused KDA chain verify with ReplaySSM or per-step snapshots on gfx950. defines: _jit_module, _octet_rows, _no_ring, supports_kda_verify_gfx950, kda_verify_gfx950 |
| [python/sglang/kernels/ops/attention/linear/lightning_attn.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/lightning_attn.py#L14-L38) | .py | defines: _fwd_diag_kernel, _fwd_kv_parallel, _fwd_kv_reduce, _fwd_none_diag_kernel, _attention, lightning_attention, _linear_attn_decode_kernel, linear_decode_forward_triton |
| [python/sglang/kernels/ops/attention/linear/seg_la.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/seg_la.py#L18-L42) | .py | doc: Copyright (c) Ant Financial Service Group and its affiliates. defines: SegLaMeta, seg_la_p_kernel, seg_la_s_kernel, seg_la_d_kernel, seg_la_mtp_kernel, seg_la_sum_kernel, seg_la_fwd |
| [python/sglang/kernels/ops/attention/linear/tma.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/ops/attention/linear/tma.py#L11-L35) | .py | doc: Shared TMA layouts for the Blackwell GDN and KDA chunk kernels. defines: make_chunk_tma_args, make_recurrent_state_tma_args, make_output_state_tma_args |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
