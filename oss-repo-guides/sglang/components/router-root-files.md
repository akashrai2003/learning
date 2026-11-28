# SGLang router: root-files

**Scope:** sgl-router/root-files · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/.gitignore :L1-L3](../../../../OSS/sglang/sgl-router/.gitignore#L1-L3) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [sgl-router/ARCHITECTURE.md :L1-L25](../../../../OSS/sglang/sgl-router/ARCHITECTURE.md#L1-L25) | .md | Headings: SGLang router architecture; 1. Overview; 1.1 Deployment Architecture; 1.2 Request routing lifecycle; 1.3 Example: load-aware routing |
| [sgl-router/BENCHMARKS.md :L1-L25](../../../../OSS/sglang/sgl-router/BENCHMARKS.md#L1-L25) | .md | Headings: sgl-router microbench harness; Scope; How to run; Quick-run Data Points (M1 MacBook, release profile); Cache-aware lookup (`HashTree`) |
| [sgl-router/Cargo.lock :L1-L25](../../../../OSS/sglang/sgl-router/Cargo.lock#L1-L25) | .lock | .lock file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [sgl-router/Cargo.toml :L1-L25](../../../../OSS/sglang/sgl-router/Cargo.toml#L1-L25) | .toml | Config sections/keys: workspace, package, lib, [bin, lints.rust, dependencies, features, dev-dependencies, [test, [test |
| [sgl-router/EXAMPLES.md :L1-L25](../../../../OSS/sglang/sgl-router/EXAMPLES.md#L1-L25) | .md | Headings: sgl-router examples; Build; Engine flags the router needs; GLM-5.3-Flash; DeepSeek-V4.1-Flash |
| [sgl-router/README.md :L1-L25](../../../../OSS/sglang/sgl-router/README.md#L1-L25) | .md | Headings: sgl-router; Architecture; Quick start; Key interfaces; HTTP endpoints |
| [sgl-router/REFERENCE.md :L1-L25](../../../../OSS/sglang/sgl-router/REFERENCE.md#L1-L25) | .md | Headings: sgl-router reference; Discovery and KV signals; PD version groups; External KV indexer; LoRA cache identity |
| [sgl-router/deny.toml :L1-L25](../../../../OSS/sglang/sgl-router/deny.toml#L1-L25) | .toml | Config sections/keys: graph, advisories, licenses, bans, sources |
| [sgl-router/pyproject.toml :L1-L25](../../../../OSS/sglang/sgl-router/pyproject.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.urls, tool.maturin |
| [sgl-router/rust-toolchain.toml :L1-L4](../../../../OSS/sglang/sgl-router/rust-toolchain.toml#L1-L4) | .toml | Config sections/keys: toolchain |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
