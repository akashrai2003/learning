# SRT layers: attention / linear

**Scope:** python/sglang/srt/layers/attention/linear · **Tracked files:** 29 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 29 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/linear/__init__.py](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/attention/linear/gdn_backend.py :L97-L121](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/gdn_backend.py#L97-L121) | .py | defines: GDNMISBatchTensors, GDNMISMetadata, _build_gdn_mis_batch_tensors, build_gdn_mis_metadata, validate_gdn_mis_backend, flashinfer_gdn_prefill_default, _validate_gdn_linear_attn_backen… |
| [python/sglang/srt/layers/attention/linear/gdn_prefill_graph.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/gdn_prefill_graph.py#L47-L71) | .py | doc: GDN extend captured inside breakable prefill CUDA graphs. defines: chunk_o_block_size, buckets_keep_chunk_o_block_size, GDNPrefillGraphMetadata |
| [python/sglang/srt/layers/attention/linear/inkling_sconv_backend.py :L84-L108](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/inkling_sconv_backend.py#L84-L108) | .py | doc: Inkling's short-conv state backend. defines: InklingShortConvMetadata, InklingShortConvAttnBackend, InklingShortConvHybridAttnBackend |
| [python/sglang/srt/layers/attention/linear/kda_backend.py :L58-L82](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kda_backend.py#L58-L82) | .py | defines: _validate_flashinfer_kda_prefill, flashinfer_kda_prefill_default, KDAKernelDispatcher, ragged_verify_dense_scatter_indices, KDAAttnBackend |
| [python/sglang/srt/layers/attention/linear/kda_backend_hip.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kda_backend_hip.py#L16-L40) | .py | doc: KDA chain spec-verify on gfx950 in one HIP kernel (kda_verify_gfx950). defines: kda_chain_verify_gfx950 |
| [python/sglang/srt/layers/attention/linear/kda_flashinfer_prefill_graph.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kda_flashinfer_prefill_graph.py#L10-L34) | .py | doc: Fixed-capacity FlashInfer KDA plans for breakable prefill graphs. defines: FlashInferKDAPrefillGraph |
| [python/sglang/srt/layers/attention/linear/kda_prefill_graph.py :L65-L89](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kda_prefill_graph.py#L65-L89) | .py | doc: KDA extend captured inside breakable prefill CUDA graphs. defines: KDAPrefillTrackRows, KDAPrefillGraphMetadata, build_track_rows, kda_extend_in_graph |
| [python/sglang/srt/layers/attention/linear/kernels/__init__.py](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/attention/linear/kernels/gdn_aiter.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/gdn_aiter.py#L6-L30) | .py | defines: AiterGDNKernel |
| [python/sglang/srt/layers/attention/linear/kernels/gdn_cutedsl.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/gdn_cutedsl.py#L27-L51) | .py | doc: CuTe DSL kernels for GDN (Gated Delta Network) linear attention. defines: CuteDSLGDNKernel |
| [python/sglang/srt/layers/attention/linear/kernels/gdn_flashinfer.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/gdn_flashinfer.py#L40-L64) | .py | doc: FlashInfer-based kernels for GDN (Gated Delta Network) linear attention. defines: copy_verify_intermediate_rows, _empty_aligned_like, _host_track_lens, maybe_build_flashinfer_checkpoin… |
| [python/sglang/srt/layers/attention/linear/kernels/gdn_flydsl.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/gdn_flydsl.py#L11-L35) | .py | doc: AITER FlyDSL prefill kernels for GDN linear attention. defines: _load_aiter_flydsl_gdn, FlyDSLGDNKernel |
| [python/sglang/srt/layers/attention/linear/kernels/gdn_triton.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/gdn_triton.py#L44-L68) | .py | defines: TritonGDNKernel |
| [python/sglang/srt/layers/attention/linear/kernels/gdn_xpu.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/gdn_xpu.py#L9-L33) | .py | defines: causal_conv1d_verify_xpu, causal_conv1d_update_xpu_dispatch, XpuGDNKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_cutedsl.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_cutedsl.py#L18-L42) | .py | defines: CuteDSLKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_flashinfer.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_flashinfer.py#L34-L58) | .py | doc: FlashInfer KDA decode/verify wrapper. defines: _get_flashinfer_kda_kernel, build_fused_accept_indices, FlashInferKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_flashinfer_prefill.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_flashinfer_prefill.py#L20-L44) | .py | doc: FlashInfer 0.7 CuTe DSL KDA prefill with radix-cache checkpoints. defines: build_flashinfer_kda_checkpoint_plan, FlashInferKDAPrefillKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_flashkda.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_flashkda.py#L17-L41) | .py | defines: _load_flash_kda, _triton_fallback, FlashKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_helion.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_helion.py#L13-L37) | .py | doc: Helion backend for Kimi Delta Attention. defines: HelionKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_nvidia.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_nvidia.py#L48-L72) | .py | doc: NVIDIA split KDA prefill backend (K1-K4 CuTe/Triton/cuTile pipeline). defines: _to_nvidia_kda_state_layout, _from_nvidia_kda_state_layout, NvidiaKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_ptx.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_ptx.py#L53-L77) | .py | doc: PTX/tcgen05 KDA chunked-prefill backend (``--linear-attn-prefill-backend ptx_kda``). defines: PtxKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kda_triton.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kda_triton.py#L27-L51) | .py | defines: TritonKDAKernel |
| [python/sglang/srt/layers/attention/linear/kernels/kernel_backend.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/kernel_backend.py#L6-L30) | .py | defines: LinearAttnKernelBase |
| [python/sglang/srt/layers/attention/linear/kernels/state_pool_io.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/kernels/state_pool_io.py#L7-L31) | .py | doc: Fixed-shape state I/O for kernels without a masked pool-index interface. defines: state_pool_indices, gather_pool_states, scatter_pool_states, PoolStaging, stage_pool_states, unstage_p… |
| [python/sglang/srt/layers/attention/linear/lightning_backend.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/lightning_backend.py#L26-L50) | .py | defines: BailingLinearKernel, LightningAttentionBackend |
| [python/sglang/srt/layers/attention/linear/linear_metadata.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/linear_metadata.py#L10-L34) | .py | defines: BailingLinearMetadata |
| [python/sglang/srt/layers/attention/linear/short_conv_backend.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/short_conv_backend.py#L57-L81) | .py | doc: Short-convolution attention backend. defines: ShortConvMetadata, ShortConvAttnBackend |
| [python/sglang/srt/layers/attention/linear/utils.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/attention/linear/utils.py#L13-L37) | .py | defines: pp_spec_stable_rows_enabled, LinearAttnKernelBackend, LinearAttnBackends, resolve_linear_attn_backends, select_verify_intermediate_state_indices, max_verify_batch_size, build_verif… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
