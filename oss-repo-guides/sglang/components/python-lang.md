# Python package: lang

**Scope:** python/sglang/lang · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Structured prompt/programming API, intermediate representation, and runtime backend clients.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/lang/api.py :L23-L47](../../../../OSS/sglang/python/sglang/lang/api.py#L23-L47) | .py | doc: Public APIs of the language. defines: function, Runtime, Engine, set_default_backend, flush_cache, get_server_info, gen, gen_int … |
| [python/sglang/lang/chat_template.py :L7-L31](../../../../OSS/sglang/python/sglang/lang/chat_template.py#L7-L31) | .py | defines: ChatTemplateStyle, ChatTemplate, register_chat_template, register_chat_template_matching_function, get_chat_template, get_chat_template_by_model_path, match_deepseek, match_orion … |
| [python/sglang/lang/choices.py :L9-L33](../../../../OSS/sglang/python/sglang/lang/choices.py#L9-L33) | .py | defines: ChoicesDecision, ChoicesSamplingMethod, TokenLengthNormalized, GreedyTokenSelection, UnconditionalLikelihoodNormalized |
| [python/sglang/lang/global_config.py :L4-L27](../../../../OSS/sglang/python/sglang/lang/global_config.py#L4-L27) | .py | doc: Global configuration for the frontend language API. defines: GlobalConfig |
| [python/sglang/lang/interpreter.py :L39-L63](../../../../OSS/sglang/python/sglang/lang/interpreter.py#L39-L63) | .py | doc: The interpreter that executes SGL programs defines: run_internal, run_program, run_program_batch, _run_program_batch_generator, cache_program, _merge_stream_meta_info, StreamExecutor, … |
| [python/sglang/lang/ir.py :L18-L42](../../../../OSS/sglang/python/sglang/lang/ir.py#L18-L42) | .py | doc: The intermediate representation. defines: SglSamplingParams, SglFunction, SglExpr, SglExprList, SglArgument, SglImage, SglVideo, SglGen … |
| [python/sglang/lang/tracer.py :L25-L49](../../../../OSS/sglang/python/sglang/lang/tracer.py#L25-L49) | .py | doc: Tracing a program. defines: StopTracing, extract_prefix_by_tracing, trace_program, TracerProgramState, TracingScope |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
