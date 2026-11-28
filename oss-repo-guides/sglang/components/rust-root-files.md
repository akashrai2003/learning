# Rust workspace: root-files

**Scope:** rust/root-files · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/Cargo.lock :L1-L25](../../../../OSS/sglang/rust/Cargo.lock#L1-L25) | .lock | .lock file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [rust/Cargo.toml :L1-L25](../../../../OSS/sglang/rust/Cargo.toml#L1-L25) | .toml | Config sections/keys: workspace, workspace.metadata.sglang, workspace.package, workspace.dependencies, profile.release, profile.ci, profile.dev |
| [rust/rust-toolchain.toml :L1-L4](../../../../OSS/sglang/rust/rust-toolchain.toml#L1-L4) | .toml | Config sections/keys: toolchain |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
