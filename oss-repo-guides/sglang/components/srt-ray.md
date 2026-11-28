# SRT ray

**Scope:** python/sglang/srt/ray · **Tracked files:** 5 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/ray/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/srt/ray/__init__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/ray/data_parallel_controller.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/ray/data_parallel_controller.py#L42-L66) | .py | doc: Ray-aware DataParallelController that launches SchedulerActors instead of mp.Process. defines: RayDataParallelController |
| [python/sglang/srt/ray/engine.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/ray/engine.py#L45-L69) | .py | doc: RayEngine - Engine subclass that launches schedulers as Ray actors. defines: RaySchedulerInitResult, _find_engine_bundle, _get_bundle_node_ip, _compute_world_size, _resolve_bundle_indi… |
| [python/sglang/srt/ray/http_server.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/ray/http_server.py#L24-L48) | .py | doc: Ray-aware HTTP server launcher. defines: launch_server |
| [python/sglang/srt/ray/scheduler_actor.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/ray/scheduler_actor.py#L31-L55) | .py | doc: Ray actor wrapper for SGLang Scheduler. defines: SchedulerActor |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
