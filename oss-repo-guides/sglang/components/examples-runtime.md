# examples: runtime

**Scope:** examples/runtime · **Tracked files:** 32 · **Revision:** 0d311f2508d8

Runnable examples show API and integration patterns; compare each with server/API tests and lifecycle/error handling.

## How the files collaborate

Read as an executable integration contract: setup/configuration, client call, streamed/non-streamed output, failure behavior and teardown. Compare with the API handler and tests so examples do not teach stale flags or omit resource cleanup.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 32 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [examples/runtime/README.md :L1-L25](../../../../OSS/sglang/examples/runtime/README.md#L1-L25) | .md | Headings: Runtime examples; Native API; Engine; Hidden States; Multimodal |
| [examples/runtime/chain_of_verification.py :L74-L98](../../../../OSS/sglang/examples/runtime/chain_of_verification.py#L74-L98) | .py | doc: Chain-of-Verification (CoVe) example for reducing LLM hallucinations with SGLang. defines: resolve_model, chat, chain_of_verification, parse_args, main |
| [examples/runtime/deepseek_v4/benchmark_deepseek_5090.py :L29-L53](../../../../OSS/sglang/examples/runtime/deepseek_v4/benchmark_deepseek_5090.py#L29-L53) | .py | doc: Run a one-shot DeepSeek V4 Flash expert-pack benchmark on one RTX 5090. defines: cache_root, artifact_dir_for_source, find_sglang_repo, format_prompt, server_url, port_in_use, detect_r… |
| [examples/runtime/engine/custom_server.py :L14-L38](../../../../OSS/sglang/examples/runtime/engine/custom_server.py#L14-L38) | .py | defines: generate, generate_stream, run_server |
| [examples/runtime/engine/embedding.py :L4-L27](../../../../OSS/sglang/examples/runtime/engine/embedding.py#L4-L27) | .py | defines: main |
| [examples/runtime/engine/fastapi_engine_inference.py :L26-L50](../../../../OSS/sglang/examples/runtime/engine/fastapi_engine_inference.py#L26-L50) | .py | doc: FastAPI server example for text generation using SGLang Engine and demonstrating client usage. defines: lifespan, generate_text, start_server, send_requests |
| [examples/runtime/engine/launch_engine.py :L8-L17](../../../../OSS/sglang/examples/runtime/engine/launch_engine.py#L8-L17) | .py | doc: This example demonstrates how to launch the offline engine. defines: main |
| [examples/runtime/engine/offline_batch_inference.py :L14-L38](../../../../OSS/sglang/examples/runtime/engine/offline_batch_inference.py#L14-L38) | .py | doc: Usage: defines: main |
| [examples/runtime/engine/offline_batch_inference_async.py :L20-L44](../../../../OSS/sglang/examples/runtime/engine/offline_batch_inference_async.py#L20-L44) | .py | doc: Usage: defines: InferenceEngine, run_server |
| [examples/runtime/engine/offline_batch_inference_eagle.py :L4-L28](../../../../OSS/sglang/examples/runtime/engine/offline_batch_inference_eagle.py#L4-L28) | .py | defines: main |
| [examples/runtime/engine/offline_batch_inference_vlm.py :L15-L39](../../../../OSS/sglang/examples/runtime/engine/offline_batch_inference_vlm.py#L15-L39) | .py | doc: Usage: defines: main |
| [examples/runtime/engine/readme.md :L1-L25](../../../../OSS/sglang/examples/runtime/engine/readme.md#L1-L25) | .md | Headings: SGLang Engine; Examples; [Offline Batch Inference](./offline_batch_inference.py); [Embedding Generation](./embedding.py); [Custom Server](./custom_server.py) |
| [examples/runtime/engine/save_remote_state.py :L45-L61](../../../../OSS/sglang/examples/runtime/engine/save_remote_state.py#L45-L61) | .py | doc: Saves each worker's model state dict directly to a checkpoint, which enables a defines: main |
| [examples/runtime/engine/save_sharded_state.py :L50-L74](../../../../OSS/sglang/examples/runtime/engine/save_sharded_state.py#L50-L74) | .py | doc: Saves each worker's model state dict directly to a checkpoint, which enables a defines: main |
| [examples/runtime/hidden_states/hidden_states_engine.py :L14-L38](../../../../OSS/sglang/examples/runtime/hidden_states/hidden_states_engine.py#L14-L38) | .py | doc: Usage: defines: main |
| [examples/runtime/hidden_states/hidden_states_server.py :L22-L46](../../../../OSS/sglang/examples/runtime/hidden_states/hidden_states_server.py#L22-L46) | .py | doc: Usage: defines: main |
| [examples/runtime/kimi_k3/benchmark_kimi_k3_5090.py :L29-L53](../../../../OSS/sglang/examples/runtime/kimi_k3/benchmark_kimi_k3_5090.py#L29-L53) | .py | doc: Run a one-shot Kimi K3 expert-pack benchmark on one RTX 5090. defines: cache_root, artifact_dir_for_source, find_sglang_repo, write_json_atomic, detect_rtx_5090, server_url, port_in_us… |
| [examples/runtime/lora.py :L16-L40](../../../../OSS/sglang/examples/runtime/lora.py#L16-L40) | .py | doc: OpenAI-compatible LoRA adapter usage with SGLang. defines: main |
| [examples/runtime/multimodal/llama3_llava_server.py :L27-L51](../../../../OSS/sglang/examples/runtime/multimodal/llama3_llava_server.py#L27-L51) | .py | doc: Usage: defines: send_request, test_concurrent, test_streaming |
| [examples/runtime/multimodal/llava_onevision_server.py :L27-L51](../../../../OSS/sglang/examples/runtime/multimodal/llava_onevision_server.py#L27-L51) | .py | doc: Usage: defines: download_video, create_openai_client, image_stream_request_test, multi_image_stream_request_test, video_stream_request_test, image_speed_test, video_speed_test, prepare… |
| [examples/runtime/multimodal/pixtral_server.py :L28-L52](../../../../OSS/sglang/examples/runtime/multimodal/pixtral_server.py#L28-L52) | .py | doc: Usage: defines: send_request, test_concurrent, test_streaming |
| [examples/runtime/multimodal/qwen_llava_server.py :L27-L51](../../../../OSS/sglang/examples/runtime/multimodal/qwen_llava_server.py#L27-L51) | .py | doc: Usage: defines: send_request, test_concurrent, test_streaming |
| [examples/runtime/multimodal_embedding.py :L1-L18](../../../../OSS/sglang/examples/runtime/multimodal_embedding.py#L1-L18) | .py | Python implementation/support module; follow imports and callers. |
| [examples/runtime/openai_chat_with_response_prefill.py :L1-L25](../../../../OSS/sglang/examples/runtime/openai_chat_with_response_prefill.py#L1-L25) | .py | doc: Usage: |
| [examples/runtime/qwen3_vl_reranker.py :L25-L49](../../../../OSS/sglang/examples/runtime/qwen3_vl_reranker.py#L25-L49) | .py | doc: Example usage of Qwen3-VL-Reranker with SGLang. defines: rerank_text_only, rerank_with_images, rerank_multimodal_query, main |
| [examples/runtime/reward_model.py :L1-L25](../../../../OSS/sglang/examples/runtime/reward_model.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [examples/runtime/semantic_scoring/semif.py :L12-L36](../../../../OSS/sglang/examples/runtime/semantic_scoring/semif.py#L12-L36) | .py | doc: Score SemIf JSONL decisions using its original prompts and an SGLang server. defines: main |
| [examples/runtime/token_in_token_out/token_in_token_out_llm_engine.py :L11-L35](../../../../OSS/sglang/examples/runtime/token_in_token_out/token_in_token_out_llm_engine.py#L11-L35) | .py | doc: This example demonstrates how to provide tokenized ids to LLM as input instead of text prompt, i.e. a token-in-token-out workflow. defines: main |
| [examples/runtime/token_in_token_out/token_in_token_out_llm_server.py :L23-L47](../../../../OSS/sglang/examples/runtime/token_in_token_out/token_in_token_out_llm_server.py#L23-L47) | .py | doc: Usage: defines: main |
| [examples/runtime/token_in_token_out/token_in_token_out_vlm_engine.py :L14-L38](../../../../OSS/sglang/examples/runtime/token_in_token_out/token_in_token_out_vlm_engine.py#L14-L38) | .py | defines: get_input_ids, token_in_out_example |
| [examples/runtime/token_in_token_out/token_in_token_out_vlm_server.py :L26-L50](../../../../OSS/sglang/examples/runtime/token_in_token_out/token_in_token_out_vlm_server.py#L26-L50) | .py | doc: Usage: defines: get_input_ids, main |
| [examples/runtime/vertex_predict.py :L33-L57](../../../../OSS/sglang/examples/runtime/vertex_predict.py#L33-L57) | .py | doc: Usage: defines: VertexPrediction, LocalVertexEndpoint |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
