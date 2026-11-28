# SRT weight cache

**Scope:** python/sglang/srt/weight_cache · **Tracked files:** 7 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/weight_cache/__init__.py :L1-L11](../../../../OSS/sglang/python/sglang/srt/weight_cache/__init__.py#L1-L11) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/weight_cache/daemon.py :L99-L123](../../../../OSS/sglang/python/sglang/srt/weight_cache/daemon.py#L99-L123) | .py | doc: Weight Cache Daemon — a persistent process that holds post-quantized, defines: WeightCacheDaemonArgs, WeightCacheDaemon, run_weight_cache_daemon, _await_cluster_ready_to_serve, spawn_w… |
| [python/sglang/srt/weight_cache/ipc_loader.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/weight_cache/ipc_loader.py#L53-L77) | .py | doc: Weight cache model loader — loads model weights from a Weight Cache Daemon. defines: _daemon_alive, WeightCacheModelLoader |
| [python/sglang/srt/weight_cache/load_diff_format.py :L103-L127](../../../../OSS/sglang/python/sglang/srt/weight_cache/load_diff_format.py#L103-L127) | .py | doc: The load-diff format: what a loaded model holds, as data that a reader installs. defines: SnapshotError, Unencodable, parse_dtype, dtype_name, view_nbytes, path_str, resolve_path, step… |
| [python/sglang/srt/weight_cache/protocol.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/weight_cache/protocol.py#L24-L48) | .py | doc: Protocol definitions for the weight cache daemon. defines: CacheConfig, hash_quant_config, get_quant_method_name, UnsupportedQuantForIPCError, _get_quant_field, _fp8_round_trips_via_ip… |
| [python/sglang/srt/weight_cache/transport.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/weight_cache/transport.py#L52-L76) | .py | doc: Pluggable tensor transport backends for weight_cache. defines: _send_fd, _recv_fd, send_fds, recv_fds, _prefix_offsets, WeightCacheTransportBackend, _check_npu_zero_copy, TorchIpcTrans… |
| [python/sglang/srt/weight_cache/vmm_layout.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/weight_cache/vmm_layout.py#L30-L54) | .py | doc: Packing layout for the ``vmm_fd`` weight cache transport. defines: VmmSlot, VmmPackPlan, _align_up, _is_int, parse_dtype, view_nbytes, plan_vmm_pack, validate_vmm_layout … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
