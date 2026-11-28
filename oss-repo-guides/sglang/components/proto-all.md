# proto: all

**Scope:** proto · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Protocol schemas define service contracts that generated bindings and Rust/Python callers must keep compatible.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [proto/sglang/api/v1/anthropic.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/anthropic.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/common.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/common.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/control.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/control.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/corpus.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/corpus.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/finish.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/finish.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/generate.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/generate.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/hicache.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/hicache.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/ollama.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/ollama.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/openai.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/openai.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/parsers.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/parsers.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/sampling.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/sampling.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/service.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/service.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/api/v1/weights.proto :L1-L25](../../../../OSS/sglang/proto/sglang/api/v1/weights.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/encoder/v1/encoder.proto :L1-L25](../../../../OSS/sglang/proto/sglang/encoder/v1/encoder.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/json/v1/options.proto :L1-L25](../../../../OSS/sglang/proto/sglang/json/v1/options.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [proto/sglang/runtime/v1/sglang.proto :L1-L25](../../../../OSS/sglang/proto/sglang/runtime/v1/sglang.proto#L1-L25) | .proto | .proto file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
