# SRT layers: moe / token dispatcher

**Scope:** python/sglang/srt/layers/moe/token_dispatcher · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk router output and expert indices into runner selection, workspace/dispatch, grouped expert GEMM, and output combine. Runner choice depends on platform, dtype, shape, parallelism and available extensions; compare fallback and optimized paths, then trace a correctness test and a benchmark for the same dispatch branch.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/moe/token_dispatcher/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/moe/token_dispatcher/ascend_ops.py :L80-L104](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/ascend_ops.py#L80-L104) | .py | doc: Ascend Ops MoE communication dispatcher. defines: AscendOpsDispatchOutput, AscendOpsCombineInput, _MC2State, _AllGatherState, _AllToAllVState, _MegaMoEState, AscendOpsDispatcher |
| [python/sglang/srt/layers/moe/token_dispatcher/base.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/base.py#L44-L68) | .py | defines: _RemovableDispatcherHandle, DispatcherBaseHooks, _PreDispatchHooks, _PostDispatchHooks, _PreCombineHooks, _PostCombineHooks, DispatchOutputChecker, DispatchOutputFormat … |
| [python/sglang/srt/layers/moe/token_dispatcher/deepep.py :L81-L105](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/deepep.py#L81-L105) | .py | defines: _set_nvshmem_qp_depth, _is_mnnvl_fabric_supported, _deepep_precompile_tp_barrier, DeepEPPDispatchHooks, DeepEPNormalDispatchOutput, DeepEPLLDispatchOutput, DeepEPNormalCombineInput… |
| [python/sglang/srt/layers/moe/token_dispatcher/deepep_v2.py :L58-L82](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/deepep_v2.py#L58-L82) | .py | defines: DeepEPv2DispatchOutput, DeepEPv2CombineInput, _raise_deepep_v2_import_error, _ensure_deepep_v2_available, _ensure_fp8_quant_available, _get_allow_hybrid_mode, _quantize_for_deepep_… |
| [python/sglang/srt/layers/moe/token_dispatcher/flashinfer.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/flashinfer.py#L70-L94) | .py | defines: _WorkspaceNamespace, _max_tokens_per_scattered_source, _scattered_source_token_counts, _max_tokens_for_namespace, FlashinferDispatchOutput, FlashinferCombineInput, FlashinferDispat… |
| [python/sglang/srt/layers/moe/token_dispatcher/flashinfer_utils.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/flashinfer_utils.py#L17-L41) | .py | defines: TorchDistributedCommBackend |
| [python/sglang/srt/layers/moe/token_dispatcher/mooncake.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/mooncake.py#L30-L54) | .py | defines: MooncakeDispatchOutput, MooncakeCombineInput, EPBuffer, _MooncakeEPDispatcherImpl, _Stage, MooncakeEPDispatcher |
| [python/sglang/srt/layers/moe/token_dispatcher/moriep.py :L63-L87](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/moriep.py#L63-L87) | .py | defines: round_logical_recv_rows, mori_recv_bound, _should_record_expert_distribution, _record_local_expert_count, _aiter_supports_mxfp8_dispatch, _mori_epv2_fp8_direct_cast_saturates, Mori… |
| [python/sglang/srt/layers/moe/token_dispatcher/nixl.py :L51-L75](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/nixl.py#L51-L75) | .py | defines: _load_nixl_ep, NixlEPBuffer, _NixlEPDispatcherImplBase, _NixlEPDispatcherImpl, _Stage, NixlEPDispatcher |
| [python/sglang/srt/layers/moe/token_dispatcher/pplx.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/pplx.py#L40-L64) | .py | defines: PplxDispatchOutput, PplxCombineInput, PplxAllToAllManager, _PplxDispatcherImpl, _Stage, PplxDispatcher |
| [python/sglang/srt/layers/moe/token_dispatcher/standard.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/layers/moe/token_dispatcher/standard.py#L53-L77) | .py | defines: StandardDispatchOutput, StandardCombineInput, _map_topk_ids_to_local_experts, _keeps_global_expert_ids, StandardDispatcher |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
