# SRT checkpoint engine

**Scope:** python/sglang/srt/checkpoint_engine · **Tracked files:** 3 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/checkpoint_engine/__init__.py :L1-L9](../../../../OSS/sglang/python/sglang/srt/checkpoint_engine/__init__.py#L1-L9) | .py | doc: Checkpoint engine module for SGLang. |
| [python/sglang/srt/checkpoint_engine/checkpoint_engine_worker.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/checkpoint_engine/checkpoint_engine_worker.py#L39-L63) | .py | doc: Checkpoint-engine integration for SGLang. defines: SGLangCheckpointEngineWorkerExtension, SGLangCheckpointEngineWorkerExtensionImpl |
| [python/sglang/srt/checkpoint_engine/update.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/checkpoint_engine/update.py#L44-L68) | .py | doc: Usage: defines: timer, check_sglang_ready, split_checkpoint_files, split_tensors, req_inference, update_weights, join, run_with_torchrun … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
