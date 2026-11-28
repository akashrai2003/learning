# examples: profiler

**Scope:** examples/profiler · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Runnable examples show API and integration patterns; compare each with server/API tests and lifecycle/error handling.

## How the files collaborate

Read as an executable integration contract: setup/configuration, client call, streamed/non-streamed output, failure behavior and teardown. Compare with the API handler and tests so examples do not teach stale flags or omit resource cleanup.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [examples/profiler/nsys_profile_tools/README.md :L1-L25](../../../../OSS/sglang/examples/profiler/nsys_profile_tools/README.md#L1-L25) | .md | Headings: gputrc2graph.py; Usage; Command-line Arguments; Notes; Example 1: analyze a single profile |
| [examples/profiler/nsys_profile_tools/gputrc2graph.py :L18-L42](../../../../OSS/sglang/examples/profiler/nsys_profile_tools/gputrc2graph.py#L18-L42) | .py | doc: This generates gpu kernel analysis output from nsys rep. Will call nsys defines: load_engine_model, GPUTrace2Graph, parse_tuple, main |
| [examples/profiler/nsys_profile_tools/sglang_engine_model.json :L1-L25](../../../../OSS/sglang/examples/profiler/nsys_profile_tools/sglang_engine_model.json#L1-L25) | .json | JSON keys: sglang |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
