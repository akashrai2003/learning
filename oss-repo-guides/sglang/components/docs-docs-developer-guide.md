# Documentation: docs/developer guide

**Scope:** docs/docs/developer_guide · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/docs/developer_guide/bench_serving.mdx :L8-L32](../../../../OSS/sglang/docs/docs/developer_guide/bench_serving.mdx#L8-L32) | .mdx | Headings: What it does; Supported backends and endpoints; Prerequisites; Quick start; Fair embedding comparison |
| [docs/docs/developer_guide/benchmark_and_profiling.mdx :L6-L30](../../../../OSS/sglang/docs/docs/developer_guide/benchmark_and_profiling.mdx#L6-L30) | .mdx | Headings: Benchmark; Profile with PyTorch Profiler; NPU profiler integration; Profile a server with `sglang.benchmark.serving`; set trace path |
| [docs/docs/developer_guide/contribution_guide.mdx :L9-L33](../../../../OSS/sglang/docs/docs/developer_guide/contribution_guide.mdx#L9-L33) | .mdx | Headings: Install SGLang from Source; Fork and clone the repository; Build from source; Format code with pre-commit; Run and add unit tests |
| [docs/docs/developer_guide/development_guide_using_docker.mdx :L10-L34](../../../../OSS/sglang/docs/docs/developer_guide/development_guide_using_docker.mdx#L10-L34) | .mdx | Headings: Setup VSCode on a Remote Host ; https://code.visualstudio.com/docs/remote/tunnels ; Setup Docker Container ; Option 1. Use the default dev container automatically from VSCode ; Op… |
| [docs/docs/developer_guide/development_jit_kernel_guide.mdx :L7-L31](../../../../OSS/sglang/docs/docs/developer_guide/development_jit_kernel_guide.mdx#L7-L31) | .mdx | Headings: Environment Setup; Code Structure; C++ Implementation; Python Interface; C++ Utilities |
| [docs/docs/developer_guide/evaluating_new_models.mdx :L12-L36](../../../../OSS/sglang/docs/docs/developer_guide/evaluating_new_models.mdx#L12-L36) | .mdx | Headings: Accuracy; LLMs; VLMs; Performance; LLMs |
| [docs/docs/developer_guide/layer_boundary.mdx :L10-L34](../../../../OSS/sglang/docs/docs/developer_guide/layer_boundary.mdx#L10-L34) | .mdx | Headings: Scope and ownership; Core concepts; Token layouts and sums; Producer contracts and output state; Residual stream |
| [docs/docs/developer_guide/msprobe_debugging_guide.mdx :L12-L36](../../../../OSS/sglang/docs/docs/developer_guide/msprobe_debugging_guide.mdx#L12-L36) | .mdx | Headings: Basic Details; Background Concepts: MSProbe Dumping Levels; Prerequisites: Install MSProbe; Key Configuration Parameters; Configuration Parameter Table |
| [docs/docs/developer_guide/overview.mdx :L1-L15](../../../../OSS/sglang/docs/docs/developer_guide/overview.mdx#L1-L15) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/developer_guide/quantization_contribution_guide.mdx :L9-L33](../../../../OSS/sglang/docs/docs/developer_guide/quantization_contribution_guide.mdx#L9-L33) | .mdx | Headings: Design Goals; Recommended File Layout; Adding or Refactoring a Quantization Method; Tests and Validation; PR Checklist |
| [docs/docs/developer_guide/release_process.mdx :L6-L21](../../../../OSS/sglang/docs/docs/developer_guide/release_process.mdx#L6-L21) | .mdx | Headings: Update the version in code; Upload the PyPI package; Make a release in GitHub |
| [docs/docs/developer_guide/serve_backend_plugins.mdx :L14-L38](../../../../OSS/sglang/docs/docs/developer_guide/serve_backend_plugins.mdx#L14-L38) | .mdx | Headings: Prerequisites; Keep one owner for the executable; Register a backend factory; Implement the backend; Handle forwarded arguments |
| [docs/docs/developer_guide/setup_github_runner.mdx :L6-L30](../../../../OSS/sglang/docs/docs/developer_guide/setup_github_runner.mdx#L6-L30) | .mdx | Headings: Add a Runner; Step 1: Start a docker container.; Nvidia; AMD; AMD just the last 2 GPUs |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
