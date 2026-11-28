# Documentation: docs/references

**Scope:** docs/docs/references · **Tracked files:** 17 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 17 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/docs/references/custom_chat_template.mdx :L22-L46](../../../../OSS/sglang/docs/docs/references/custom_chat_template.mdx#L22-L46) | .mdx | Headings: JSON Format; Jinja Format |
| [docs/docs/references/environment_variables.mdx :L12-L36](../../../../OSS/sglang/docs/docs/references/environment_variables.mdx#L12-L36) | .mdx | Headings: General Configuration; Performance Tuning; DeepGEMM Configuration (Advanced Optimization); DeepEP Configuration; MORI Configuration |
| [docs/docs/references/faq.mdx :L6-L30](../../../../OSS/sglang/docs/docs/references/faq.mdx#L6-L30) | .mdx | Headings: Troubleshooting; CUDA Out of Memory; CUDA Error: Illegal Memory Access Encountered; The server hangs; Frequently Asked Questions |
| [docs/docs/references/frontend/choices_methods.mdx :L10-L34](../../../../OSS/sglang/docs/docs/references/frontend/choices_methods.mdx#L10-L34) | .mdx | Headings: Methods; Token Length Normalized; Greedy Token Selection; Unconditional Likelihood Normalized |
| [docs/docs/references/frontend/frontend_index.mdx :L1-L7](../../../../OSS/sglang/docs/docs/references/frontend/frontend_index.mdx#L1-L7) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/references/frontend/frontend_tutorial.mdx :L8-L32](../../../../OSS/sglang/docs/docs/references/frontend/frontend_tutorial.mdx#L8-L32) | .mdx | Headings: Launch A Server; Basic Usage; Multi-turn Dialog; Control flow; Parallelism |
| [docs/docs/references/multi_node_deployment/deploy_on_k8s.mdx :L16-L40](../../../../OSS/sglang/docs/docs/references/multi_node_deployment/deploy_on_k8s.mdx#L16-L40) | .mdx | Headings: Prerequisites; Basic example; RDMA RoCE case; Debug; RoCE scenario |
| [docs/docs/references/multi_node_deployment/lws_pd/lws_pd_deploy.mdx :L6-L30](../../../../OSS/sglang/docs/docs/references/multi_node_deployment/lws_pd/lws_pd_deploy.mdx#L6-L30) | .mdx | Headings: 0. Prerequisites; 1. Image Preparation; 2. Deployment Manifest Files; Prefill; - name: NVSHMEM_HCA_PE_MAPPING |
| [docs/docs/references/multi_node_deployment/multi_node.mdx :L6-L30](../../../../OSS/sglang/docs/docs/references/multi_node_deployment/multi_node.mdx#L6-L30) | .mdx | Headings: Llama 3.1 405B; replace 172.16.4.52:20000 with your own node ip address and port of the first node; DeepSeek V3/R1; Multi-Node Inference on SLURM; Define parameters |
| [docs/docs/references/multi_node_deployment/multi_node_index.mdx :L1-L11](../../../../OSS/sglang/docs/docs/references/multi_node_deployment/multi_node_index.mdx#L1-L11) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/references/multi_node_deployment/rbg_pd/deepseekv32_pd.mdx :L6-L30](../../../../OSS/sglang/docs/docs/references/multi_node_deployment/rbg_pd/deepseekv32_pd.mdx#L6-L30) | .mdx | Headings: 0. Prerequisites; 1. Image Preparation; 2. All In One manifest file; sgl-router discovers workers through EndpointSlices, which carry their Service's labels; FAQ |
| [docs/docs/references/nightly_precision_regression.mdx :L1-L25](../../../../OSS/sglang/docs/docs/references/nightly_precision_regression.mdx#L1-L25) | .mdx | Headings: Nightly Precision Regression Testing; Overview; How It Works; Step-by-step flow; Key components |
| [docs/docs/references/overview.mdx :L1-L13](../../../../OSS/sglang/docs/docs/references/overview.mdx#L1-L13) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/references/post_training_integration.mdx :L19-L34](../../../../OSS/sglang/docs/docs/references/post_training_integration.mdx#L19-L34) | .mdx | Headings: Adoption; Collaboration |
| [docs/docs/references/production_metrics.mdx :L10-L34](../../../../OSS/sglang/docs/docs/references/production_metrics.mdx#L10-L34) | .mdx | Headings: Language model metrics; HELP sglang:prompt_tokens_total Number of prefill tokens processed.; TYPE sglang:prompt_tokens_total counter; HELP sglang:generation_tokens_total Number of… |
| [docs/docs/references/production_request_trace.mdx :L10-L34](../../../../OSS/sglang/docs/docs/references/production_request_trace.mdx#L10-L34) | .mdx | Headings: Setup Guide; Async Tracing (Reducing Performance Overhead); How to add Tracing for slices you're interested in?(API introduction); How to Extend the Tracing Framework to Support C… |
| [docs/docs/references/torch_compile_cache.mdx :L1-L16](../../../../OSS/sglang/docs/docs/references/torch_compile_cache.mdx#L1-L16) | .mdx | Documentation/content file; read with its site navigation or caller. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
