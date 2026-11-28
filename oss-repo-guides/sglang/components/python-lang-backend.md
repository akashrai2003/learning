# Python package: lang/backend

**Scope:** python/sglang/lang/backend · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/lang/backend/anthropic.py :L12-L36](../../../../OSS/sglang/python/sglang/lang/backend/anthropic.py#L12-L36) | .py | defines: Anthropic |
| [python/sglang/lang/backend/base_backend.py :L9-L33](../../../../OSS/sglang/python/sglang/lang/backend/base_backend.py#L9-L33) | .py | defines: BaseBackend |
| [python/sglang/lang/backend/crusoe.py :L10-L34](../../../../OSS/sglang/python/sglang/lang/backend/crusoe.py#L10-L34) | .py | defines: Crusoe |
| [python/sglang/lang/backend/litellm.py :L15-L39](../../../../OSS/sglang/python/sglang/lang/backend/litellm.py#L15-L39) | .py | defines: LiteLLM |
| [python/sglang/lang/backend/openai.py :L25-L49](../../../../OSS/sglang/python/sglang/lang/backend/openai.py#L25-L49) | .py | defines: create_logit_bias_int, TokenUsage, OpenAI, openai_completion, openai_completion_stream |
| [python/sglang/lang/backend/runtime_endpoint.py :L29-L53](../../../../OSS/sglang/python/sglang/lang/backend/runtime_endpoint.py#L29-L53) | .py | defines: RuntimeEndpoint, compute_normalized_prompt_logprobs, Runtime |
| [python/sglang/lang/backend/vertexai.py :L20-L44](../../../../OSS/sglang/python/sglang/lang/backend/vertexai.py#L20-L44) | .py | defines: VertexAI |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
