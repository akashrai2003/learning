# Documentation: docs/sglang-diffusion

**Scope:** docs/docs/sglang-diffusion · **Tracked files:** 31 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 31 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/docs/sglang-diffusion/api/cli.mdx :L8-L32](../../../../OSS/sglang/docs/docs/sglang-diffusion/api/cli.mdx#L8-L32) | .mdx | Headings: Overlay repos for non-diffusers models; Quick Start; Generate; Serve; Common Options |
| [docs/docs/sglang-diffusion/api/openai_api.mdx :L8-L32](../../../../OSS/sglang/docs/docs/sglang-diffusion/api/openai_api.mdx#L8-L32) | .mdx | Headings: Prerequisites; Serve; Start the server; Served model name; Discover the served model |
| [docs/docs/sglang-diffusion/api/post_processing.mdx :L18-L42](../../../../OSS/sglang/docs/docs/sglang-diffusion/api/post_processing.mdx#L18-L42) | .mdx | Headings: Frame Interpolation (video only); CLI Arguments; Supported Models; Example; Upscaling (image and video) |
| [docs/docs/sglang-diffusion/attention_backends.mdx :L8-L32](../../../../OSS/sglang/docs/docs/sglang-diffusion/attention_backends.mdx#L8-L32) | .mdx | Headings: Overview; Backend options; Selection priority; Per-role overrides; Configuration |
| [docs/docs/sglang-diffusion/cache_dit.mdx :L8-L32](../../../../OSS/sglang/docs/docs/sglang-diffusion/cache_dit.mdx#L8-L32) | .mdx | Headings: Overview; Basic Usage; Diffusers Backend; Single GPU inference; Distributed inference |
| [docs/docs/sglang-diffusion/caching-acceleration.mdx :L7-L31](../../../../OSS/sglang/docs/docs/sglang-diffusion/caching-acceleration.mdx#L7-L31) | .mdx | Headings: Conditioning cache; Matching and correctness; Coverage and limits; Overview; Cache-DiT |
| [docs/docs/sglang-diffusion/ci_perf.mdx :L5-L29](../../../../OSS/sglang/docs/docs/sglang-diffusion/ci_perf.mdx#L5-L29) | .mdx | Headings: Sequential Request Checks; Perf Baseline Generation Script; Usage; Nightly Comparison Telemetry |
| [docs/docs/sglang-diffusion/comfyui.mdx :L14-L38](../../../../OSS/sglang/docs/docs/sglang-diffusion/comfyui.mdx#L14-L38) | .mdx | Headings: Install the plugin; Integrated mode; How a sampler step reaches the worker |
| [docs/docs/sglang-diffusion/compatibility_matrix.mdx :L8-L30](../../../../OSS/sglang/docs/docs/sglang-diffusion/compatibility_matrix.mdx#L8-L30) | .mdx | Headings: Supported model inventory |
| [docs/docs/sglang-diffusion/contributing.mdx :L9-L33](../../../../OSS/sglang/docs/docs/sglang-diffusion/contributing.mdx#L9-L33) | .mdx | Headings: Contributor Guides; On AI-Assisted ("Vibe Coding") PRs; Pull request titles; Performance Reporting; How to Generate a Report |
| [docs/docs/sglang-diffusion/deployment_cookbook.mdx :L9-L33](../../../../OSS/sglang/docs/docs/sglang-diffusion/deployment_cookbook.mdx#L9-L33) | .mdx | Headings: Quick Rule; Health Probes; Checkpoint read failures; Stable Model Identity; Performance Modes |
| [docs/docs/sglang-diffusion/disaggregation.mdx :L9-L33](../../../../OSS/sglang/docs/docs/sglang-diffusion/disaggregation.mdx#L9-L33) | .mdx | Headings: Quick Start; Single-Machine Example (Verified); Terminal 1: Encoder (GPU 0); Terminal 2: Denoiser (GPU 1); Terminal 3: Decoder (GPU 2) |
| [docs/docs/sglang-diffusion/dynamic_batching.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/dynamic_batching.mdx#L11-L35) | .mdx | Headings: Enable; Compatibility; Image; Video; Notes |
| [docs/docs/sglang-diffusion/encoder_parallel.mdx :L29-L53](../../../../OSS/sglang/docs/docs/sglang-diffusion/encoder_parallel.mdx#L29-L53) | .mdx | Headings: Which Mode Wins; Numerics; Recommended Commands; Interaction With Other Flags |
| [docs/docs/sglang-diffusion/environment_variables.mdx :L5-L29](../../../../OSS/sglang/docs/docs/sglang-diffusion/environment_variables.mdx#L5-L29) | .mdx | Headings: Runtime; Platform-Specific; Apple MPS; ROCm (AMD GPUs); Quantization |
| [docs/docs/sglang-diffusion/fused_kernels.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/fused_kernels.mdx#L11-L35) | .mdx | Headings: Numerical contracts and quality tiers; Enabling the request-gated set; Kernel inventory; Normalization; adaLN modulation and gating |
| [docs/docs/sglang-diffusion/index.mdx :L14-L38](../../../../OSS/sglang/docs/docs/sglang-diffusion/index.mdx#L14-L38) | .mdx | Headings: Key Features; Quick Start; Start Here; Additional Documentation; Developer Documentation |
| [docs/docs/sglang-diffusion/installation.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/installation.mdx#L11-L35) | .mdx | Headings: Install on NVIDIA GPUs; Generate or serve; AMD GPUs (ROCm); Moore Threads GPUs (MUSA); Clone the repository |
| [docs/docs/sglang-diffusion/models_with_ar.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/models_with_ar.mdx#L11-L35) | .mdx | Headings: GLM-Image Quick Start; Terminal 1 : launch server; Terminal 2 : launch client; Terminal 1 : launch server with AR model; Terminal 2 : launch server with Diffusion model |
| [docs/docs/sglang-diffusion/models_with_pe.mdx :L21-L45](../../../../OSS/sglang/docs/docs/sglang-diffusion/models_with_pe.mdx#L21-L45) | .mdx | Headings: Deploy two services; Configure the enhancer; Task-specific templates and sampling; Choose a model combination; ERNIE-Image's checkpoint-provided enhancer |
| [docs/docs/sglang-diffusion/parallelism.mdx :L22-L46](../../../../OSS/sglang/docs/docs/sglang-diffusion/parallelism.mdx#L22-L46) | .mdx | Headings: The axes; What happens to the shapes; Constraints; The Ulysses transport; Which axes tolerate crossing nodes |
| [docs/docs/sglang-diffusion/performance-optimization.mdx :L13-L37](../../../../OSS/sglang/docs/docs/sglang-diffusion/performance-optimization.mdx#L13-L37) | .mdx | Headings: Start Here; Image and Video Input Processing; Choose a request quality tier; Library numerics below the tiers; Output-Preserving / Lossless-Style Levers |
| [docs/docs/sglang-diffusion/production_metrics.mdx :L6-L30](../../../../OSS/sglang/docs/docs/sglang-diffusion/production_metrics.mdx#L6-L30) | .mdx | Headings: Enable metrics; Metric reference; Disaggregated serving; Query throughput |
| [docs/docs/sglang-diffusion/profiling.mdx :L8-L32](../../../../OSS/sglang/docs/docs/sglang-diffusion/profiling.mdx#L8-L32) | .mdx | Headings: PyTorch Profiler; Denoising Stage Profiling; Full Pipeline Profiling; Image API requests; Output Location |
| [docs/docs/sglang-diffusion/progressive_resolution.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/progressive_resolution.mdx#L11-L35) | .mdx | Headings: Overview; Parameters; FLUX.1; Usage; Choosing delta |
| [docs/docs/sglang-diffusion/quantization.mdx :L14-L38](../../../../OSS/sglang/docs/docs/sglang-diffusion/quantization.mdx#L14-L38) | .mdx | Headings: Quick Reference; Quantized Component Repositories; Quant Families; Causal KV-Cache Quantization; Storage Policy |
| [docs/docs/sglang-diffusion/realtime_models.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/realtime_models.mdx#L11-L35) | .mdx | Headings: Execution Modes; Supported Realtime Pipelines; Causal Cache Controls; Deployment Considerations |
| [docs/docs/sglang-diffusion/ring_sp_performance.mdx :L36-L60](../../../../OSS/sglang/docs/docs/sglang-diffusion/ring_sp_performance.mdx#L36-L60) | .mdx | Headings: Choosing The Attention Exchange; Recommended Commands; Ulysses Sequence Parallelism; K/V-Gather Sequence Parallelism; Tensor Plus Sequence Parallelism |
| [docs/docs/sglang-diffusion/spectrum.mdx :L11-L35](../../../../OSS/sglang/docs/docs/sglang-diffusion/spectrum.mdx#L11-L35) | .mdx | Headings: Quick start; Scope and constraints; Advanced controls |
| [docs/docs/sglang-diffusion/support_new_models.mdx :L10-L34](../../../../OSS/sglang/docs/docs/sglang-diffusion/support_new_models.mdx#L10-L34) | .mdx | Headings: Read the Code in This Order; Place helpers with their owners; Out-of-Tree Models and Pipelines; Start With the Smallest Change; Minimal File Map |
| [docs/docs/sglang-diffusion/teacache.mdx :L12-L36](../../../../OSS/sglang/docs/docs/sglang-diffusion/teacache.mdx#L12-L36) | .mdx | Headings: Overview; How It Works; L1 Distance Tracking; Cache Decision; CFG Support |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
