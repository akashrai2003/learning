# examples: frontend language

**Scope:** examples/frontend_language · **Tracked files:** 37 · **Revision:** 0d311f2508d8

Runnable examples show API and integration patterns; compare each with server/API tests and lifecycle/error handling.

## How the files collaborate

Read as an executable integration contract: setup/configuration, client call, streamed/non-streamed output, failure behavior and teardown. Compare with the API handler and tests so examples do not teach stale flags or omit resource cleanup.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 37 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [examples/frontend_language/quick_start/anthropic_example_chat.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/anthropic_example_chat.py#L11-L35) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/anthropic_example_complete.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/anthropic_example_complete.py#L11-L35) | .py | doc: Usage: defines: few_shot_qa, single, stream, batch |
| [examples/frontend_language/quick_start/azure_openai_example_chat.py :L13-L37](../../../../OSS/sglang/examples/frontend_language/quick_start/azure_openai_example_chat.py#L13-L37) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/gemini_example_chat.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/gemini_example_chat.py#L11-L35) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/gemini_example_complete.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/gemini_example_complete.py#L11-L35) | .py | doc: Usage: defines: few_shot_qa, single, stream, batch |
| [examples/frontend_language/quick_start/gemini_example_multimodal_chat.py :L11-L30](../../../../OSS/sglang/examples/frontend_language/quick_start/gemini_example_multimodal_chat.py#L11-L30) | .py | doc: Usage: defines: image_qa |
| [examples/frontend_language/quick_start/images/cat.jpeg](../../../../OSS/sglang/examples/frontend_language/quick_start/images/cat.jpeg) | .jpeg | Binary/data resource, 345,163 bytes; inspect its consuming code or fixture metadata. |
| [examples/frontend_language/quick_start/images/dog.jpeg](../../../../OSS/sglang/examples/frontend_language/quick_start/images/dog.jpeg) | .jpeg | Binary/data resource, 416,580 bytes; inspect its consuming code or fixture metadata. |
| [examples/frontend_language/quick_start/local_example_chat.py :L10-L34](../../../../OSS/sglang/examples/frontend_language/quick_start/local_example_chat.py#L10-L34) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/local_example_complete.py :L10-L34](../../../../OSS/sglang/examples/frontend_language/quick_start/local_example_complete.py#L10-L34) | .py | doc: Usage: defines: few_shot_qa, single, stream, batch |
| [examples/frontend_language/quick_start/local_example_llava_next.py :L10-L34](../../../../OSS/sglang/examples/frontend_language/quick_start/local_example_llava_next.py#L10-L34) | .py | doc: Usage: python3 local_example_llava_next.py defines: image_qa, single, stream, batch |
| [examples/frontend_language/quick_start/openai_example_chat.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/openai_example_chat.py#L11-L35) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/openai_example_complete.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/openai_example_complete.py#L11-L35) | .py | doc: Usage: defines: few_shot_qa, single, stream, batch |
| [examples/frontend_language/quick_start/openai_example_n.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/openai_example_n.py#L11-L35) | .py | doc: Usage: defines: multi_turn_question, single, batch |
| [examples/frontend_language/quick_start/openai_example_o1.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/quick_start/openai_example_o1.py#L11-L35) | .py | doc: Usage: defines: multi_turn_question, single, batch |
| [examples/frontend_language/quick_start/openrouter_example_chat.py :L13-L37](../../../../OSS/sglang/examples/frontend_language/quick_start/openrouter_example_chat.py#L13-L37) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/orcarouter_example_chat.py :L13-L37](../../../../OSS/sglang/examples/frontend_language/quick_start/orcarouter_example_chat.py#L13-L37) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/together_example_chat.py :L13-L37](../../../../OSS/sglang/examples/frontend_language/quick_start/together_example_chat.py#L13-L37) | .py | doc: Usage: defines: multi_turn_question, single, stream, batch |
| [examples/frontend_language/quick_start/together_example_complete.py :L13-L37](../../../../OSS/sglang/examples/frontend_language/quick_start/together_example_complete.py#L13-L37) | .py | doc: Usage: defines: few_shot_qa, single, stream, batch |
| [examples/frontend_language/usage/chinese_regex.py :L22-L46](../../../../OSS/sglang/examples/frontend_language/usage/chinese_regex.py#L22-L46) | .py | defines: character_gen, main |
| [examples/frontend_language/usage/choices_logprob.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/usage/choices_logprob.py#L11-L35) | .py | doc: Usage: defines: tool_use, main |
| [examples/frontend_language/usage/cot_decoding.py :L13-L37](../../../../OSS/sglang/examples/frontend_language/usage/cot_decoding.py#L13-L37) | .py | defines: cot_decoding |
| [examples/frontend_language/usage/json_decode.py :L33-L57](../../../../OSS/sglang/examples/frontend_language/usage/json_decode.py#L33-L57) | .py | doc: Usage: defines: character_gen, driver_character_gen, Weapon, Wizard, pydantic_wizard_gen, driver_pydantic_wizard_gen |
| [examples/frontend_language/usage/json_logprobs.py :L15-L39](../../../../OSS/sglang/examples/frontend_language/usage/json_logprobs.py#L15-L39) | .py | defines: openai_api_request, srt_api_request, pretty_print |
| [examples/frontend_language/usage/llava_video/srt_example_llava_v.py :L20-L44](../../../../OSS/sglang/examples/frontend_language/usage/llava_video/srt_example_llava_v.py#L20-L44) | .py | doc: Usage: defines: video_qa, single, split_into_chunks, save_batch_results, compile_and_cleanup_final_results, find_video_files, batch |
| [examples/frontend_language/usage/llava_video/srt_example_llava_v.sh :L1-L25](../../../../OSS/sglang/examples/frontend_language/usage/llava_video/srt_example_llava_v.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/frontend_language/usage/openai_chat_speculative.py :L24-L48](../../../../OSS/sglang/examples/frontend_language/usage/openai_chat_speculative.py#L24-L48) | .py | doc: Usage: defines: gen_character_spec, gen_character_spec_no_few_shot, gen_character_normal, multi_turn_question, test_spec_single_turn, test_inaccurate_spec_single_turn, test_normal_sing… |
| [examples/frontend_language/usage/openai_speculative.py :L10-L34](../../../../OSS/sglang/examples/frontend_language/usage/openai_speculative.py#L10-L34) | .py | doc: Usage: defines: gen_character_spec, gen_character_no_spec, gen_character_spec_no_few_shot |
| [examples/frontend_language/usage/parallel_sample.py :L10-L34](../../../../OSS/sglang/examples/frontend_language/usage/parallel_sample.py#L10-L34) | .py | doc: Usage: defines: parallel_sample |
| [examples/frontend_language/usage/rag_using_parea/trace_and_evaluate_rag_using_parea.ipynb :L1-L25](../../../../OSS/sglang/examples/frontend_language/usage/rag_using_parea/trace_and_evaluate_rag_using_parea.ipynb#L1-L25) | .ipynb | .ipynb file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/frontend_language/usage/readme_examples.py :L11-L35](../../../../OSS/sglang/examples/frontend_language/usage/readme_examples.py#L11-L35) | .py | doc: Usage: defines: tool_use, tip_suggestion, regular_expression_gen, text_qa, driver_tool_use, driver_tip_suggestion, driver_regex, driver_batching … |
| [examples/frontend_language/usage/sgl_gen_min_tokens.py :L12-L35](../../../../OSS/sglang/examples/frontend_language/usage/sgl_gen_min_tokens.py#L12-L35) | .py | doc: This example demonstrates how to use `min_tokens` to enforce sgl.gen to generate a longer sequence defines: long_answer, short_answer |
| [examples/frontend_language/usage/streaming.py :L12-L36](../../../../OSS/sglang/examples/frontend_language/usage/streaming.py#L12-L36) | .py | doc: Usage: defines: multi_turn_question, stream_a_variable, async_stream |
| [examples/frontend_language/usage/triton/Dockerfile :L1-L10](../../../../OSS/sglang/examples/frontend_language/usage/triton/Dockerfile#L1-L10) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/frontend_language/usage/triton/README.md :L1-L25](../../../../OSS/sglang/examples/frontend_language/usage/triton/README.md#L1-L25) | .md | Headings: sglang_triton |
| [examples/frontend_language/usage/triton/models/character_generation/1/model.py :L12-L36](../../../../OSS/sglang/examples/frontend_language/usage/triton/models/character_generation/1/model.py#L12-L36) | .py | defines: Character, character_gen, TritonPythonModel |
| [examples/frontend_language/usage/triton/models/character_generation/config.pbtxt :L1-L23](../../../../OSS/sglang/examples/frontend_language/usage/triton/models/character_generation/config.pbtxt#L1-L23) | .pbtxt | .pbtxt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
