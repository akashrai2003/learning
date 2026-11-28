# SRT layers: communication

**Scope:** python/sglang/srt/layers/communication · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/communication/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/layers/communication/__init__.py#L1-L1) | .py | doc: Runtime integration and state for fused communication operators. |
| [python/sglang/srt/layers/communication/gemma4_ar_fusion.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/layers/communication/gemma4_ar_fusion.py#L31-L55) | .py | doc: Gemma-4 fused all-reduce sites: glue between ``models/gemma4_causal.py`` and defines: _tma_aligned_rows, scales_view, requested, _State, _get_state, _Symm, _symm_buffer, Gemma4ArFusion |
| [python/sglang/srt/layers/communication/k3_ar_fusion.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/layers/communication/k3_ar_fusion.py#L42-L66) | .py | doc: K3 MNNVL fused all-reduce dispatch. defines: _push_max_bytes, _State, _get_state, enabled, _Buffer, _max_buffer_rows, _create_buffer, symm_buffer … |
| [python/sglang/srt/layers/communication/k3_sp_collective.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/layers/communication/k3_sp_collective.py#L42-L66) | .py | doc: K3 SP-MoE MNNVL reduce-scatter/all-gather dispatch. defines: _State, _init_state, _create_sp_symm_buffers, enabled, _symm_buffer, requires_symmetric_rs, get_o_proj_output_buffer, regis… |
| [python/sglang/srt/layers/communication/kda_dwdp/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/srt/layers/communication/kda_dwdp/__init__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/communication/kda_dwdp/layout.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/communication/kda_dwdp/layout.py#L13-L37) | .py | doc: Where each DWDP group rank's slice of a layer's weights sits in its shard and in a gather slot. defines: _align, ParamSpec, Piece, CopyOp, UnitLayout, shard_group_layout |
| [python/sglang/srt/layers/communication/kda_dwdp/manager.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/layers/communication/kda_dwdp/manager.py#L41-L65) | .py | doc: DWDP for Kimi-K3 KDA projections and replicated shared experts (``--kda-dwdp-size N``). defines: DwdpWeights, KdaDwdp |
| [python/sglang/srt/layers/communication/kda_dwdp/prefetch.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/layers/communication/kda_dwdp/prefetch.py#L10-L34) | .py | doc: Double-buffered prefetch of per-layer weights on a copy stream. defines: SlotPrefetcher |
| [python/sglang/srt/layers/communication/kda_dwdp/store.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/layers/communication/kda_dwdp/store.py#L31-L55) | .py | doc: DWDP weight memory: this rank's shard, every group peer's shard mapped over NVLink, and the gather slots. defines: ShardStore, _release |
| [python/sglang/srt/layers/communication/muse_spark_finalize_workspace.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/communication/muse_spark_finalize_workspace.py#L24-L48) | .py | doc: TP symmetric-workspace push slots for the fused Muse Spark MoE finalize + all-reduce. defines: FinalizePushWorkspace |
| [python/sglang/srt/layers/communication/muse_spark_gemm_ag.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/layers/communication/muse_spark_gemm_ag.py#L33-L57) | .py | doc: Column-parallel bf16 GEMM + all-gather for a replicated projection at decode M. defines: muse_workspace, reserve_projection_workspace, gemm_local, gemm_ag |
| [python/sglang/srt/layers/communication/sp_collective_gemm_workspace.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/layers/communication/sp_collective_gemm_workspace.py#L15-L39) | .py | doc: SP collective GEMM workspaces, cached by (kind, group, width, dtype, device). defines: SPCollectiveGemmWorkspace, sp_collective_gemm_workspace |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
