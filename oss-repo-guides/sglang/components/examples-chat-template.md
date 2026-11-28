# examples: chat template

**Scope:** examples/chat_template · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Runnable examples show API and integration patterns; compare each with server/API tests and lifecycle/error handling.

## How the files collaborate

Read as an executable integration contract: setup/configuration, client call, streamed/non-streamed output, failure behavior and teardown. Compare with the API handler and tests so examples do not teach stale flags or omit resource cleanup.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [examples/chat_template/qwen3_reranker.jinja :L1-L7](../../../../OSS/sglang/examples/chat_template/qwen3_reranker.jinja#L1-L7) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/qwen3_vl_reranker.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/qwen3_vl_reranker.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/tool_chat_template_deepseekr1.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/tool_chat_template_deepseekr1.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/tool_chat_template_deepseekv3.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/tool_chat_template_deepseekv3.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/tool_chat_template_deepseekv31.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/tool_chat_template_deepseekv31.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/tool_chat_template_deepseekv32.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/tool_chat_template_deepseekv32.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/tool_chat_template_llama3.1_json.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/tool_chat_template_llama3.1_json.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/tool_chat_template_llama4_pythonic.jinja :L1-L25](../../../../OSS/sglang/examples/chat_template/tool_chat_template_llama4_pythonic.jinja#L1-L25) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [examples/chat_template/vision_template_sarashina_vl.jinja :L1-L9](../../../../OSS/sglang/examples/chat_template/vision_template_sarashina_vl.jinja#L1-L9) | .jinja | .jinja file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
