# Documentation: docs/advanced features

**Scope:** docs/docs/advanced_features · **Tracked files:** 54 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 54 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/docs/advanced_features/adaptive_speculative_decoding.mdx :L10-L34](../../../../OSS/sglang/docs/docs/advanced_features/adaptive_speculative_decoding.mdx#L10-L34) | .mdx | Headings: Current support; Why adaptive steps help; Design overview; Per-batch-size independent tracking; Runtime flow |
| [docs/docs/advanced_features/attention_backend.mdx :L15-L39](../../../../OSS/sglang/docs/docs/advanced_features/attention_backend.mdx#L15-L39) | .mdx | Headings: Support Matrix; MHA Backends; MLA Backends; GDN Attention Backends; DSA Attention Backend |
| [docs/docs/advanced_features/breakable_cuda_graph.mdx :L7-L31](../../../../OSS/sglang/docs/docs/advanced_features/breakable_cuda_graph.mdx#L7-L31) | .mdx | Headings: Motivation; Usage; Debug Mode: Run Everything Eagerly; Selective Graph Breaks in Model Code; Pool-owned outputs |
| [docs/docs/advanced_features/checkpoint_engine.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/checkpoint_engine.mdx#L8-L32) | .mdx | Headings: Overview; Installation; Architecture; Usage Examples; Single Node Setup |
| [docs/docs/advanced_features/cuda_graph_for_multi_modal_encoder.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/cuda_graph_for_multi_modal_encoder.mdx#L6-L30) | .mdx | Headings: Motivation; Design and Restrictions; Dynamic inputs to fit static constraints of CUDA Graph; Stable addresses; Attention backend arguments |
| [docs/docs/advanced_features/cuda_graph_persistence.mdx :L7-L31](../../../../OSS/sglang/docs/docs/advanced_features/cuda_graph_persistence.mdx#L7-L31) | .mdx | Headings: Overview; Installation; Usage; First start: capture as usual and write the archive (./foundry_archive by default).; Later starts: restore the graphs from the archive. |
| [docs/docs/advanced_features/dcp.mdx :L13-L37](../../../../OSS/sglang/docs/docs/advanced_features/dcp.mdx#L13-L37) | .mdx | Headings: Enable DCP; Why decode context parallelism?; Architecture; Virtual KV layout; MLA decode dataflow |
| [docs/docs/advanced_features/deterministic_inference.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/deterministic_inference.mdx#L6-L30) | .mdx | Headings: Why Deterministic Inference Matters; The Root Cause of Non-Determinism; SGLang's Solution; Supported Backends; Usage |
| [docs/docs/advanced_features/dp_dpa_router_guide.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/dp_dpa_router_guide.mdx#L9-L33) | .mdx | Headings: Data Parallelism (DP); Key characteristics; Data Parallelism Attention (DPA); The Problem with Tensor Parallelism for MLA Models; How DPA Works |
| [docs/docs/advanced_features/dp_for_multi_modal_encoder.mdx :L20-L33](../../../../OSS/sglang/docs/docs/advanced_features/dp_for_multi_modal_encoder.mdx#L20-L33) | .mdx | Headings: Command Example; Known supported models |
| [docs/docs/advanced_features/engram.mdx :L15-L39](../../../../OSS/sglang/docs/docs/advanced_features/engram.mdx#L15-L39) | .mdx | Headings: Usage; Default: rows split across the TP group in GPU memory; over NVLink, each rank reads its; tokens' rows from the owning GPU.; Rows in host memory, one shard per rank: frees t… |
| [docs/docs/advanced_features/epd_disaggregation.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/epd_disaggregation.mdx#L6-L30) | .mdx | Headings: Why and What is EPD Disaggregation?; Usage; Encoder transfer with Mooncake; encoder; language-only server |
| [docs/docs/advanced_features/expert_parallelism.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/expert_parallelism.mdx#L8-L32) | .mdx | Headings: Supported Backends and Selection Guidance; Backends for All-to-All Communication; Backends for MoE Computation; Examples; Extensible EP Framework |
| [docs/docs/advanced_features/forward_hooks.mdx :L7-L31](../../../../OSS/sglang/docs/docs/advanced_features/forward_hooks.mdx#L7-L31) | .mdx | Headings: Model Hooks; Configuration overview; Top-level fields; Hook spec schema; `name` (optional) |
| [docs/docs/advanced_features/hicache.mdx :L1-L8](../../../../OSS/sglang/docs/docs/advanced_features/hicache.mdx#L1-L8) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/advanced_features/hicache_best_practices.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/hicache_best_practices.mdx#L6-L30) | .mdx | Headings: Why HiCache Matters; Configuration Guidelines; Core HiCache Parameters; Essential HiCache flags; Key Configurations with Storage Backends Enabled |
| [docs/docs/advanced_features/hicache_design.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/hicache_design.mdx#L8-L32) | .mdx | Headings: Why and What is HiCache?; System Design; Overall Architecture; Tier Sharing Scope; HiRadixTree: Metadata Organization in HiCache |
| [docs/docs/advanced_features/hicache_storage_runtime_attach_detach.mdx :L16-L40](../../../../OSS/sglang/docs/docs/advanced_features/hicache_storage_runtime_attach_detach.mdx#L16-L40) | .mdx | Headings: 1. Background and implementation overview; 1.1 Architecture / control path; 2. Idle-state requirement (strict); 2.1 DP (data parallel) semantics; 3. How to use (HTTP Admin API) |
| [docs/docs/advanced_features/hisparse_guide.mdx :L11-L35](../../../../OSS/sglang/docs/docs/advanced_features/hisparse_guide.mdx#L11-L35) | .mdx | Headings: Why HiSparse?; Design Overview; Decode Workflow; PD Disaggregation Integration (Direct-to-Host); Server Arguments |
| [docs/docs/advanced_features/hybrid_cache_checkpoints.mdx :L18-L40](../../../../OSS/sglang/docs/docs/advanced_features/hybrid_cache_checkpoints.mdx#L18-L40) | .mdx | Headings: What level 2 changes; Measured; Related options |
| [docs/docs/advanced_features/hybrid_model_memory.mdx :L16-L40](../../../../OSS/sglang/docs/docs/advanced_features/hybrid_model_memory.mdx#L16-L40) | .mdx | Headings: Read the split from the boot log; Two ways to run out; Size the pools; Model defaults |
| [docs/docs/advanced_features/hyperparameter_tuning.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/hyperparameter_tuning.mdx#L6-L30) | .mdx | Headings: Achieving high throughput for offline batch inference; Adjust the request submission speed to control `#queue-req`; Achieve a high `token usage`; Tune `--mem-fraction-static` to i… |
| [docs/docs/advanced_features/kv_cache_sharing.mdx :L11-L35](../../../../OSS/sglang/docs/docs/advanced_features/kv_cache_sharing.mdx#L11-L35) | .mdx | Headings: How it works; Shared logical tree, distributed pages; Gather one layer at a time; HiCache and MTP integration; Usage example |
| [docs/docs/advanced_features/llm-d.mdx :L11-L35](../../../../OSS/sglang/docs/docs/advanced_features/llm-d.mdx#L11-L35) | .mdx | Headings: What llm-d adds to an SGLang deployment; Kubernetes-native gateway; Performance; Get started; Current scope |
| [docs/docs/advanced_features/lora.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/lora.mdx#L9-L33) | .mdx | Headings: Arguments for LoRA Serving; Usage; Serving Single Adaptor; Serving Multiple Adaptors; Dynamic LoRA loading |
| [docs/docs/advanced_features/model_loading.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/model_loading.mdx#L8-L32) | .mdx | Headings: How loading works; Load formats; Model loader extra config; Weight-loading performance flags; See also |
| [docs/docs/advanced_features/object_storage.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/object_storage.mdx#L9-L33) | .mdx | Headings: Overview; Supported Storage Backends; Quick Start; Basic Usage; S3 |
| [docs/docs/advanced_features/observability.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/observability.mdx#L6-L30) | .mdx | Headings: Production Metrics; Logging; Request Dump and Replay; Crash Dump and Replay |
| [docs/docs/advanced_features/overview.mdx :L1-L22](../../../../OSS/sglang/docs/docs/advanced_features/overview.mdx#L1-L22) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/advanced_features/paged_experts.mdx :L12-L36](../../../../OSS/sglang/docs/docs/advanced_features/paged_experts.mdx#L12-L36) | .mdx | Headings: Why Paged Experts?; Usage; Related Parameters; Supported Configurations and Limitations; How It Works |
| [docs/docs/advanced_features/pd_disaggregation.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/pd_disaggregation.mdx#L6-L30) | .mdx | Headings: Why and What is PD Disaggregation?; Issues with Unified Scheduling; Decode allocation policy; Profiling in PD Disaggregation Mode; One-Token Requests Without a Decode |
| [docs/docs/advanced_features/pipeline_parallelism.mdx :L6-L30](../../../../OSS/sglang/docs/docs/advanced_features/pipeline_parallelism.mdx#L6-L30) | .mdx | Headings: Why Pipeline Parallelism?; Implementation Refactoring based on Async Communication; Guidance about Dynamic Chunking; Why Dynamic Chunking; Chunked Prefill Size and Smoothing Factor |
| [docs/docs/advanced_features/prefill_cp.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/prefill_cp.mdx#L9-L33) | .mdx | Headings: Why prefill context parallelism?; Architecture; Strategy interface; Zigzag strategy; Interleave strategy |
| [docs/docs/advanced_features/quantization.mdx :L23-L47](../../../../OSS/sglang/docs/docs/advanced_features/quantization.mdx#L23-L47) | .mdx | Headings: Platform Compatibility; GEMM Backends for FP4/FP8 Quantization; `--fp8-gemm-backend` (Blockwise FP8 GEMM); Tuned tiles for per-token x per-channel FP8; `--fp4-gemm-backend` (NVFP4… |
| [docs/docs/advanced_features/quantized_kv_cache.mdx :L16-L40](../../../../OSS/sglang/docs/docs/advanced_features/quantized_kv_cache.mdx#L16-L40) | .mdx | Headings: Supported Formats; FP8 Format; FP4 Format; INT8 Format (Ascend NPU); Platform-registered formats |
| [docs/docs/advanced_features/radix_eviction_policy.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/radix_eviction_policy.mdx#L9-L33) | .mdx | Headings: How eviction picks a victim; Available policies; Tuning a policy; Policy parameters; `slru` parameters |
| [docs/docs/advanced_features/reasoning_aware_compression.mdx :L15-L39](../../../../OSS/sglang/docs/docs/advanced_features/reasoning_aware_compression.mdx#L15-L39) | .mdx | Headings: The problem; The fix; Using it; Evaluating a pruned reasoning model; Related |
| [docs/docs/advanced_features/rfork.mdx :L10-L34](../../../../OSS/sglang/docs/docs/advanced_features/rfork.mdx#L10-L34) | .mdx | Headings: Usage; NCCL as backend; TransferEngine as backend; ModelExpress as backend |
| [docs/docs/advanced_features/separate_reasoning.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/separate_reasoning.mdx#L8-L32) | .mdx | Headings: Supported Models & Parsers; Model-Specific Behaviors; Usage; Launching the Server; OpenAI Compatible API |
| [docs/docs/advanced_features/server_arguments.mdx :L12-L36](../../../../OSS/sglang/docs/docs/advanced_features/server_arguments.mdx#L12-L36) | .mdx | Headings: Common launch commands; Model and tokenizer; HTTP server; Quantization and data type; Memory and scheduling |
| [docs/docs/advanced_features/server_arguments_undocumented.txt :L1-L25](../../../../OSS/sglang/docs/docs/advanced_features/server_arguments_undocumented.txt#L1-L25) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/docs/advanced_features/session_radix_cache.mdx :L11-L35](../../../../OSS/sglang/docs/docs/advanced_features/session_radix_cache.mdx#L11-L35) | .mdx | Headings: Enable the cache; Pass and close the session; Eviction behavior |
| [docs/docs/advanced_features/sglang_for_rl.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/sglang_for_rl.mdx#L8-L32) | .mdx | Headings: Why SGLang for RL Lifecycle?; Fine-Grained Engine Sleep and Wake Up; Server flag; Release Memory; Resume Memory |
| [docs/docs/advanced_features/sglang_simulator.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/sglang_simulator.mdx#L9-L33) | .mdx | Headings: Supported scope; Install from the SGLang repository; Start a simulator server; Send a workload; Read the results |
| [docs/docs/advanced_features/speculative_decoding.mdx :L8-L32](../../../../OSS/sglang/docs/docs/advanced_features/speculative_decoding.mdx#L8-L32) | .mdx | Headings: Summary; Jump to sections; Quick guidance; Method comparison (mini table); Performance Highlights |
| [docs/docs/advanced_features/structured_outputs.mdx :L26-L50](../../../../OSS/sglang/docs/docs/advanced_features/structured_outputs.mdx#L26-L50) | .mdx | Headings: OpenAI Compatible API; JSON; Define the schema using Pydantic; validate the JSON response by the pydantic model; EBNF |
| [docs/docs/advanced_features/structured_outputs_for_reasoning_models.mdx :L12-L36](../../../../OSS/sglang/docs/docs/advanced_features/structured_outputs_for_reasoning_models.mdx#L12-L36) | .mdx | Headings: Supported Models; Usage; OpenAI Compatible API; JSON; Define the schema using Pydantic |
| [docs/docs/advanced_features/synthid_text_watermarking.mdx :L10-L34](../../../../OSS/sglang/docs/docs/advanced_features/synthid_text_watermarking.mdx#L10-L34) | .mdx | Headings: Server configuration; Request control; Sampling; Speculative decoding; Unsupported configurations |
| [docs/docs/advanced_features/text_watermarking.mdx :L13-L37](../../../../OSS/sglang/docs/docs/advanced_features/text_watermarking.mdx#L13-L37) | .mdx | Headings: How it works; Generation; Hash contract; Detection; Server configuration |
| [docs/docs/advanced_features/thinking_budget.mdx :L15-L39](../../../../OSS/sglang/docs/docs/advanced_features/thinking_budget.mdx#L15-L39) | .mdx | Headings: Chat-template hints; Hard budget with strict thinking; Behavior; Native `/generate` API; OpenAI chat completions API |
| [docs/docs/advanced_features/tool_parser.mdx :L9-L33](../../../../OSS/sglang/docs/docs/advanced_features/tool_parser.mdx#L9-L33) | .mdx | Headings: Currently supported parsers:; OpenAI Compatible API; Launching the Server; Define Tools for Function Call; Define tools |
| [docs/docs/advanced_features/unified_memory.mdx :L12-L36](../../../../OSS/sglang/docs/docs/advanced_features/unified_memory.mdx#L12-L36) | .mdx | Headings: What changes; Sub-pools and bands; Supported models; Attention, linear-attention and Mamba backends; Quick start |
| [docs/docs/advanced_features/unified_memory_design.mdx :L10-L34](../../../../OSS/sglang/docs/docs/advanced_features/unified_memory_design.mdx#L10-L34) | .mdx | Headings: Module map; From declarations to an arena; Ids; Capacity and admission; Allocation |
| [docs/docs/advanced_features/vlm_query.mdx :L12-L36](../../../../OSS/sglang/docs/docs/advanced_features/vlm_query.mdx#L12-L36) | .mdx | Headings: Understanding the Three Input Formats; 1. **Raw Images** - Simplest approach; 2. **Processor Output** - For custom preprocessing; 3. **Precomputed Embeddings** - For maximum perfo… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
