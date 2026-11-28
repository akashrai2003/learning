# JIT kernels: csrc/dsa

**Scope:** python/sglang/kernels/jit/csrc/dsa · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/dsa/dcp_fused_topk.cuh :L135-L159](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/dcp_fused_topk.cuh#L135-L159) | .cuh | Native symbols: Barrier, Verdict, Params, Window, RankHit, SearchResult, Broadcast, alignas |
| [python/sglang/kernels/jit/csrc/dsa/dcp_push_combine.cuh :L46-L70](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/dcp_push_combine.cuh#L46-L70) | .cuh | Native symbols: alignas, Params, DcpPushCombineKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/dsa/dcp_topk_hip.cuh :L38-L62](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/dcp_topk_hip.cuh#L38-L62) | .cuh | Native symbols: Smem, Threshold, RowKeys, CandidateKeys, DcpLocalCandidatesHip, DcpLocalCandidatesChunkedHip, DcpGlobalSlotsHip, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/dsa/dcp_topk_merge.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/dcp_topk_merge.cuh#L33-L57) | .cuh | Native symbols: Smem, Params, DcpTopKMergeKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/dsa/flashmla_token_pack.cuh :L26-L50](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/flashmla_token_pack.cuh#L26-L50) | .cuh | Native symbols: Params, DeviceGuard, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/dsa/fused_store_index_cache.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/fused_store_index_cache.cuh#L18-L42) | .cuh | Native symbols: FusedStoreCacheParam, FusedStoreCacheIndexerKernel, fused_store_indexer_cache |
| [python/sglang/kernels/jit/csrc/dsa/kpool_topk_transform.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/kpool_topk_transform.cuh#L36-L60) | .cuh | Native symbols: FastTopKParams, KpoolTopKTransformKernel, convert_to_uint8, convert_to_uint32, make_topk_key, fast_topk_cuda_tl_impl, transform_kpool_token, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/fp4_indexer.cuh :L75-L99](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/fp4_indexer.cuh#L75-L99) | .cuh | Native symbols: Fp4IndexerParams, Fp4IndexerImpl, Barrier, alignas, Smem, Ring, BlockProducer, WarpRole |
| [python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/fp8_indexer.cuh :L81-L105](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/fp8_indexer.cuh#L81-L105) | .cuh | Native symbols: Fp8IndexerTensorMaps, Fp8IndexerParams, WeightsReg, WeightsSmem, Fp8IndexerImpl, Barrier, Smem, Ring |
| [python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/topk_candidates_bf16.cuh :L44-L68](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/topk_candidates_bf16.cuh#L44-L68) | .cuh | Native symbols: TopKCandidatesBF16Params, TopKCandidatesBF16Impl, Smem, TopKCandidatesBF16Kernel, __launch_bounds__, topk_candidates_bf16_kernel |
| [python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/topk_candidates_common.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/topk_candidates_common.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/topk_candidates_fp32.cuh :L57-L81](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/dsa/litetopk_prefill/topk_candidates_fp32.cuh#L57-L81) | .cuh | Native symbols: TopKCandidatesFP32Params, TopKCandidatesFP32Impl, Smem, TopKCandidatesFP32Kernel, __launch_bounds__, topk_candidates_fp32_kernel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
