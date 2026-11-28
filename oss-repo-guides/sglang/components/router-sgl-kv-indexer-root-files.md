# SGLang router: sgl-kv-indexer/root-files

**Scope:** sgl-router/sgl-kv-indexer/root-files · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/sgl-kv-indexer/.gitignore :L1-L3](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/.gitignore#L1-L3) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [sgl-router/sgl-kv-indexer/Cargo.toml :L1-L25](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/Cargo.toml#L1-L25) | .toml | Config sections/keys: package, lib, [bin, [bin, dependencies, build-dependencies |
| [sgl-router/sgl-kv-indexer/README.md :L1-L25](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/README.md#L1-L25) | .md | Headings: SGL KV Indexer (in-memory build); Architecture; Operational contract; In-memory data model; Build |
| [sgl-router/sgl-kv-indexer/build.rs :L3-L15](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/build.rs#L3-L15) | .rs | Rust declarations: main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
