# Kernel operation wrappers: mamba

**Scope:** python/sglang/kernels/ops/mamba · **Tracked files:** 23 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 23 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/mamba/__init__.py :L47-L71](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/__init__.py#L47-L71) | .py | doc: State-space / Mamba kernels (causal conv1d). defines: causal_conv1d_fwd, causal_conv1d_update |
| [python/sglang/kernels/ops/mamba/causal_conv1d.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/causal_conv1d.py#L22-L46) | .py | doc: JIT depthwise causal conv1d: prefill (``fwd``) and decode (``update``). defines: _jit_causal_conv1d_module, causal_conv1d_fwd, causal_conv1d_update |
| [python/sglang/kernels/ops/mamba/causal_conv1d_triton.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/causal_conv1d_triton.py#L26-L50) | .py | defines: _causal_conv1d_fwd_kernel, _causal_conv1d_fn_triton, CausalConv1dOp, causal_conv1d_fn, _causal_conv1d_update_kernel, causal_conv1d_update |
| [python/sglang/kernels/ops/mamba/cutedsl_gated_conv.py :L46-L70](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/cutedsl_gated_conv.py#L46-L70) | .py | doc: Width-generic gated causal conv1d (CuTe DSL). defines: _compiled, _zero_bias, _decode_kernel, _decode_host, gated_causal_conv1d_decode, _prefill_kernel, _prefill_host, gated_causal_con… |
| [python/sglang/kernels/ops/mamba/gdn_prefill_track.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/gdn_prefill_track.py#L27-L51) | .py | doc: Prefix-cache track copies for the CUDA-graph captured GDN extend. defines: _gdn_track_conv_window_kernel, _gdn_track_ssm_kernel, gdn_track_conv_window, gdn_track_ssm_state |
| [python/sglang/kernels/ops/mamba/inkling2_sconv.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/inkling2_sconv.py#L26-L50) | .py | defines: _sconv_kernel, _sconv_prefill_kernel, _sconv_module, _cuda_sconv, short_convolution, routed_sconv_epilogue |
| [python/sglang/kernels/ops/mamba/inkling_sconv.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/inkling_sconv.py#L20-L44) | .py | doc: CUDA-JIT implementations of the Inkling short-convolution kernels. defines: _jit_causal_conv1d_module, causal_conv1d, _jit_update_sconv_cache_module, update_sconv_cache, _jit_gather_sc… |
| [python/sglang/kernels/ops/mamba/kda_prefill_track.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/kda_prefill_track.py#L28-L52) | .py | doc: Prefix-cache track copies for the CUDA-graph captured KDA extend. defines: _kda_track_conv_window_kernel, _kda_track_ssm_kernel, kda_track_conv_window, kda_track_ssm_state |
| [python/sglang/kernels/ops/mamba/lfm_short_conv.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/lfm_short_conv.py#L18-L42) | .py | doc: Gate-fused BF16 short convolution used by LFM2 on CUDA. defines: _lfm_short_conv_prefill_kernel, _lfm_short_conv_decode_kernel, can_use_fused_lfm_short_conv, can_dispatch_fused_lfm_sho… |
| [python/sglang/kernels/ops/mamba/mamba_state_indices_triton.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/mamba_state_indices_triton.py#L25-L49) | .py | doc: Fused replay-prep state-indices kernel for the mamba cuda-graph path. defines: _fused_replay_state_indices_kernel, fused_replay_state_indices |
| [python/sglang/kernels/ops/mamba/mamba_state_scatter_triton.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/mamba_state_scatter_triton.py#L19-L43) | .py | doc: Fused Triton kernel for Mamba state scatter operations. defines: _require_entry_contiguous_dst, _copy_track_chunk, track_mamba_state_if_needed_kernel, _num_sms, _launch_track_mamba_sta… |
| [python/sglang/kernels/ops/mamba/qwen4_short_conv.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/qwen4_short_conv.py#L13-L37) | .py | defines: _qwen4_short_conv_state_kernel, can_fuse_qwen4_short_conv_state, fused_qwen4_short_conv_state, _qwen4_varlen_conv_kernel, _qwen4_varlen_state_writeback_kernel, can_fuse_qwen4_varle… |
| [python/sglang/kernels/ops/mamba/sconv_tracking.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/sconv_tracking.py#L13-L37) | .py | doc: Prepare short-convolution checkpoint windows in a single Triton launch. defines: _track_conv_indices_kernel, fill_track_conv_indices |
| [python/sglang/kernels/ops/mamba/transfer_mamba.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/transfer_mamba.py#L29-L53) | .py | doc: JIT-compiled Mamba KV cache transfer kernel. defines: _jit_transfer_mamba_module, transfer_kv_mamba_pf_lf, transfer_kv_mamba_lf_pf |
| [python/sglang/kernels/ops/mamba/triton_ops/__init__.py :L1-L13](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/__init__.py#L1-L13) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/ops/mamba/triton_ops/autotune.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/autotune.py#L12-L36) | .py | defines: _tile_footprint, prune_oversized_tiles |
| [python/sglang/kernels/ops/mamba/triton_ops/mamba_ssm.py :L36-L60](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/mamba_ssm.py#L36-L60) | .py | defines: convert_rs_fp16x2, _selective_scan_update_kernel, selective_state_update |
| [python/sglang/kernels/ops/mamba/triton_ops/ssd_bmm.py :L81-L105](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/ssd_bmm.py#L81-L105) | .py | defines: _bmm_chunk_fwd_kernel, _bmm_chunk_fwd |
| [python/sglang/kernels/ops/mamba/triton_ops/ssd_chunk_scan.py :L162-L186](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/ssd_chunk_scan.py#L162-L186) | .py | defines: _chunk_scan_fwd_kernel, _chunk_scan_fwd |
| [python/sglang/kernels/ops/mamba/triton_ops/ssd_chunk_state.py :L37-L61](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/ssd_chunk_state.py#L37-L61) | .py | defines: _chunk_cumsum_fwd_kernel, _chunk_state_fwd_kernel, _chunk_state_varlen_kernel, _chunk_cumsum_fwd, _chunk_state_fwd, chunk_state_varlen |
| [python/sglang/kernels/ops/mamba/triton_ops/ssd_combined.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/ssd_combined.py#L24-L48) | .py | defines: is_int_pow_2, _track_states_at, _mamba_chunk_scan_combined_fwd, mamba_chunk_scan_combined |
| [python/sglang/kernels/ops/mamba/triton_ops/ssd_state_passing.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/ssd_state_passing.py#L34-L58) | .py | defines: _state_passing_fwd_kernel, _state_passing_fwd |
| [python/sglang/kernels/ops/mamba/triton_ops/ssu_dispatch.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/mamba/triton_ops/ssu_dispatch.py#L15-L39) | .py | defines: MambaSSUBackend, TritonSSUBackend, FlashInferSSUBackend, initialize_mamba_selective_state_update_backend, selective_state_update |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
