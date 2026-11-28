# SRT layers: moe / dwdp

**Scope:** python/sglang/srt/layers/moe/dwdp · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk router output and expert indices into runner selection, workspace/dispatch, grouped expert GEMM, and output combine. Runner choice depends on platform, dtype, shape, parallelism and available extensions; compare fallback and optimized paths, then trace a correctness test and a benchmark for the same dispatch branch.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/moe/dwdp/__init__.py :L1-L13](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/__init__.py#L1-L13) | .py | doc: DWDP (Distributed Weight Data Parallelism): MoE prefill with tokens kept on-rank and peer expert weights prefetched via NVLink into a composite VMM address space. |
| [python/sglang/srt/layers/moe/dwdp/dwdp_manager.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/dwdp_manager.py#L34-L58) | .py | doc: Global singleton orchestrating the DWDP lifecycle from setup(model) to cleanup(). defines: DwdpManager |
| [python/sglang/srt/layers/moe/dwdp/layout.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/layout.py#L19-L43) | .py | doc: Expert ownership and page-aligned memory layout computation for DWDP. defines: DwdpExpertLayout, WeightSpec, EdgeInfo, PageAlignedLayout, MnnvlHandleSet, compute_peer_ranges, lookup_ow… |
| [python/sglang/srt/layers/moe/dwdp/page_pool.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/page_pool.py#L24-L48) | .py | doc: Double-buffered pool of local VMM pages backing the remote regions of the composite VA. defines: PagePool, compute_slot_sizes |
| [python/sglang/srt/layers/moe/dwdp/transport.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/transport.py#L34-L58) | .py | doc: Cross-rank expert weight handle exchange (FABRIC or POSIX fd) and peer view import. defines: _close_fds, _copy_local_weights_to_handles, DWDPTransport |
| [python/sglang/srt/layers/moe/dwdp/weight_buffer.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/weight_buffer.py#L28-L52) | .py | doc: Composite VA presenting a contiguous full-expert weight tensor per (layer, weight). defines: WeightBuffer |
| [python/sglang/srt/layers/moe/dwdp/weight_manager.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/layers/moe/dwdp/weight_manager.py#L18-L42) | .py | doc: Double-buffered async prefetch of peer expert weights into the composite VA. defines: DWDPWeightManager |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
