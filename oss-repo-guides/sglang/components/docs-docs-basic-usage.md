# Documentation: docs/basic usage

**Scope:** docs/docs/basic_usage · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/docs/basic_usage/anthropic_api.mdx :L21-L45](../../../../OSS/sglang/docs/docs/basic_usage/anthropic_api.mdx#L21-L45) | .mdx | Headings: Launch A Server; Send A Message; Non-Streaming; A reasoning model may emit a `thinking` block before the `text` block —; pick the text block rather than assuming content[0]. |
| [docs/docs/basic_usage/aws_sagemaker.mdx :L13-L37](../../../../OSS/sglang/docs/docs/basic_usage/aws_sagemaker.mdx#L13-L37) | .mdx | Headings: Container image; Specifying the model; Deploy with the SageMaker Python SDK; Cleanup; Deploy with Boto3 |
| [docs/docs/basic_usage/native_api.mdx :L31-L55](../../../../OSS/sglang/docs/docs/basic_usage/native_api.mdx#L31-L55) | .mdx | Headings: Launch A Server; Sent with the admin endpoints below; Generate (text generation model); Get Model Info; Get Server Info |
| [docs/docs/basic_usage/offline_engine_api.mdx :L20-L44](../../../../OSS/sglang/docs/docs/basic_usage/offline_engine_api.mdx#L20-L44) | .mdx | Headings: Nest Asyncio; Advanced Usage; Offline Batch Inference; launch the offline engine; Non-streaming Synchronous Generation |
| [docs/docs/basic_usage/ollama_api.mdx :L8-L32](../../../../OSS/sglang/docs/docs/basic_usage/ollama_api.mdx#L8-L32) | .mdx | Headings: Prerequisites; Install the Ollama Python library (for Python client usage); Endpoints; Quick Start; 1. Launch SGLang Server |
| [docs/docs/basic_usage/openai_api.mdx :L1-L9](../../../../OSS/sglang/docs/docs/basic_usage/openai_api.mdx#L1-L9) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/basic_usage/openai_api_completions.mdx :L16-L40](../../../../OSS/sglang/docs/docs/basic_usage/openai_api_completions.mdx#L16-L40) | .mdx | Headings: Launch A Server; Chat Completions; Usage; Model Thinking/Reasoning Support; Supported Models and Configuration |
| [docs/docs/basic_usage/openai_api_embeddings.mdx :L13-L37](../../../../OSS/sglang/docs/docs/basic_usage/openai_api_embeddings.mdx#L13-L37) | .mdx | Headings: Launch A Server; Using cURL; Using Python Requests; Using OpenAI Python Client; Text embedding example |
| [docs/docs/basic_usage/openai_api_vision.mdx :L14-L38](../../../../OSS/sglang/docs/docs/basic_usage/openai_api_vision.mdx#L14-L38) | .mdx | Headings: Launch A Server; Using cURL; Using Python Requests; Using OpenAI Python Client; Multiple-Image Inputs |
| [docs/docs/basic_usage/overview.mdx :L1-L12](../../../../OSS/sglang/docs/docs/basic_usage/overview.mdx#L1-L12) | .mdx | Documentation/content file; read with its site navigation or caller. |
| [docs/docs/basic_usage/sampling_params.mdx :L9-L33](../../../../OSS/sglang/docs/docs/basic_usage/sampling_params.mdx#L9-L33) | .mdx | Headings: `/generate` Endpoint; Sampling parameters; Note on defaults; Use model-provided defaults from generation_config.json (default behavior); Use SGLang/OpenAI constant defaults instead |
| [docs/docs/basic_usage/send_request.mdx :L13-L37](../../../../OSS/sglang/docs/docs/basic_usage/send_request.mdx#L13-L37) | .mdx | Headings: Launch A Server; This is equivalent to running the following command in your terminal; python3 -m sglang.launch_server --model-path qwen/qwen2.5-0.5b-instruct --host 0.0.0.0; Usin… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
