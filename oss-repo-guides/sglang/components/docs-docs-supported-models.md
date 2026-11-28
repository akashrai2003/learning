# Documentation: docs/supported-models

**Scope:** docs/docs/supported-models · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/docs/supported-models/classify_models.mdx :L6-L30](../../../../OSS/sglang/docs/docs/supported-models/classify_models.mdx#L6-L30) | .mdx | Headings: Overview; API Endpoint; Request Format; Parameters; Response Format |
| [docs/docs/supported-models/decision_models.mdx :L12-L36](../../../../OSS/sglang/docs/docs/supported-models/decision_models.mdx#L12-L36) | .mdx | Headings: Supported models; Launch command; Example request; Image inputs; How answers are computed |
| [docs/docs/supported-models/diffusion_language_models.mdx :L6-L30](../../../../OSS/sglang/docs/docs/supported-models/diffusion_language_models.mdx#L6-L30) | .mdx | Headings: Example Launch Command; First-Done-First-Out (FDFO) Scheduling; Example Configuration File; Confidence threshold for accepting predicted tokens; - Higher values: More conservative… |
| [docs/docs/supported-models/embedding_models.mdx :L11-L35](../../../../OSS/sglang/docs/docs/supported-models/embedding_models.mdx#L11-L35) | .mdx | Headings: Quick Start; Launch Server; EmbeddingGemma; Nemotron-3-Embed; Client Request |
| [docs/docs/supported-models/generative_models.mdx :L6-L30](../../../../OSS/sglang/docs/docs/supported-models/generative_models.mdx#L6-L30) | .mdx | Headings: Example launch Command; Supported models |
| [docs/docs/supported-models/mindspore_models.mdx :L4-L28](../../../../OSS/sglang/docs/docs/supported-models/mindspore_models.mdx#L4-L28) | .mdx | Headings: Introduction; Requirements; Supported Models; Installation; Run Model |
| [docs/docs/supported-models/modelscope.mdx :L1-L25](../../../../OSS/sglang/docs/docs/supported-models/modelscope.mdx#L1-L25) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/supported-models/multimodal_language_models.mdx :L8-L32](../../../../OSS/sglang/docs/docs/supported-models/multimodal_language_models.mdx#L8-L32) | .mdx | Headings: Example launch Command; Supported models; Audio Transcription; Launch Command; Example Request |
| [docs/docs/supported-models/rerank_models.mdx :L17-L41](../../../../OSS/sglang/docs/docs/supported-models/rerank_models.mdx#L17-L41) | .mdx | Headings: Supported rerank models; Cross-Encoder Rerank (embedding runner); Launch Command; Example Client Request; Qwen3-Reranker (decoder-only yes/no rerank) |
| [docs/docs/supported-models/reward_models.mdx :L9-L30](../../../../OSS/sglang/docs/docs/supported-models/reward_models.mdx#L9-L30) | .mdx | Headings: Example launch Command; Supported models |
| [docs/docs/supported-models/support_new_models.mdx :L8-L32](../../../../OSS/sglang/docs/docs/supported-models/support_new_models.mdx#L8-L32) | .mdx | Headings: How to Support a New Language Model; How to Support a New Multimodal Large Language Model; Testing and Debugging; Interactive Debugging; Add the Model to the Test Suite |
| [docs/docs/supported-models/transformers_fallback.mdx :L6-L30](../../../../OSS/sglang/docs/docs/supported-models/transformers_fallback.mdx#L6-L30) | .mdx | Headings: Example launch Command; Supported features; Quantization; Remote code |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
