# Documentation: site/snippets/root-files

**Scope:** docs/site/snippets/root-files · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/src/snippets/_agentx.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_agentx.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/src/snippets/_deployment.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_deployment.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/src/snippets/_kimi_k31_mamba_ratio_calculator.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_kimi_k31_mamba_ratio_calculator.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/src/snippets/_kimi_k3_mamba_ratio_calculator.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_kimi_k3_mamba_ratio_calculator.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/src/snippets/_playground.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_playground.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/src/snippets/_popular_models.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_popular_models.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/src/snippets/_qwen38_mamba_ratio_calculator.jsx :L1-L25](../../../../OSS/sglang/docs/src/snippets/_qwen38_mamba_ratio_calculator.jsx#L1-L25) | .jsx | .jsx file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
