# SRT layers: moe / paged experts

**Scope:** python/sglang/srt/layers/moe/paged_experts · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk router output and expert indices into runner selection, workspace/dispatch, grouped expert GEMM, and output combine. Runner choice depends on platform, dtype, shape, parallelism and available extensions; compare fallback and optimized paths, then trace a correctness test and a benchmark for the same dispatch branch.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/moe/paged_experts/__init__.py :L1-L18](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/__init__.py#L1-L18) | .py | doc: Paged experts: serve an MoE model whose routed experts do not fit in GPU memory. |
| [python/sglang/srt/layers/moe/paged_experts/disk_tier.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/disk_tier.py#L53-L77) | .py | doc: The disk tier: where a layer's experts live when the host budget cannot hold them all. defines: ModelContext, current_model, max_slots, host_memory_budget_bytes, get_exec_moe, token_ro… |
| [python/sglang/srt/layers/moe/paged_experts/executor.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/executor.py#L30-L54) | .py | doc: Runs a paged forward step: page in, the wave's GEMMs, merge and finish per the runner defines: EagerExecutor, DeviceExecutor |
| [python/sglang/srt/layers/moe/paged_experts/expert_cache.py :L89-L113](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/expert_cache.py#L89-L113) | .py | doc: The expert cache (``--paged-experts-enable-disk``); see "The expert cache" in defines: _once, hint_disk, cache_root, ObjectLayout, _encode_header, _decode_header, _pack, write_experts … |
| [python/sglang/srt/layers/moe/paged_experts/formats.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/formats.py#L41-L65) | .py | doc: The fused-MoE methods paged experts runs, one ``ExpertFormat`` each, and how their experts defines: ExpertFormat, expert_params, _QuietThread, _quiet, PostLoad, build_store, Unquantize… |
| [python/sglang/srt/layers/moe/paged_experts/method.py :L63-L87](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/method.py#L63-L87) | .py | doc: The fused-MoE method that wires paged experts into a ``FusedMoE`` layer. defines: PagedExpertsMoEMethod, _row_bytes, _slot_table_bytes, pooled_empty, make_for_layer, _requested_num_res… |
| [python/sglang/srt/layers/moe/paged_experts/precopy.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/precopy.py#L42-L66) | .py | doc: Pre-copy of the next MoE layer's predicted experts. defines: copy_blocks, Precopy, join, counts, maybe_log, _routing_ok, _copies_ahead, install |
| [python/sglang/srt/layers/moe/paged_experts/residency.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/residency.py#L17-L41) | .py | doc: Which expert sits in which GPU slot, and how a step's experts are split into waves. defines: Wave, LRUPolicy, plan_waves, DeviceResidency |
| [python/sglang/srt/layers/moe/paged_experts/runners.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/runners.py#L26-L50) | .py | doc: What paged experts needs from a fused-MoE runner backend, one ``RunnerContract`` per backend. defines: run_on_slots, runner_config, RunnerContract, _padded_hidden, _pad_rows, _compact_… |
| [python/sglang/srt/layers/moe/paged_experts/sizing.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/sizing.py#L29-L53) | .py | doc: K, the experts per MoE layer resident on the GPU, with ``--paged-experts-num-resident auto`` defines: KVFloor, _requests_set, kv_floor, static_budget_bytes, _mamba_charge, _mamba_share… |
| [python/sglang/srt/layers/moe/paged_experts/store.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/moe/paged_experts/store.py#L34-L58) | .py | doc: The host copy of every expert, the transfer of experts into GPU slots, and the loads that defines: _pin_until_freed, _unregister, rows_like, HostExpertStore, ExpertLoads, _libc, _madvi… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
