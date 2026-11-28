# Manual tests: lang frontend

**Scope:** test/manual/lang_frontend · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/lang_frontend/test_bind_cache.py :L7-L31](../../../../OSS/sglang/test/manual/lang_frontend/test_bind_cache.py#L7-L31) | .py | defines: TestBind |
| [test/manual/lang_frontend/test_choices.py :L55-L79](../../../../OSS/sglang/test/manual/lang_frontend/test_choices.py#L55-L79) | .py | defines: TestChoices |
| [test/manual/lang_frontend/test_jump_forward.py :L29-L53](../../../../OSS/sglang/test/manual/lang_frontend/test_jump_forward.py#L29-L53) | .py | defines: regex_gen, json_gen, Weapon, Armor, Character, character_gen, main |
| [test/manual/lang_frontend/test_openai_backend.py :L23-L47](../../../../OSS/sglang/test/manual/lang_frontend/test_openai_backend.py#L23-L47) | .py | defines: TestOpenAIBackend |
| [test/manual/lang_frontend/test_separate_reasoning.py :L15-L39](../../../../OSS/sglang/test/manual/lang_frontend/test_separate_reasoning.py#L15-L39) | .py | doc: Tests for the separate_reasoning functionality in sglang. defines: TestSeparateReasoning |
| [test/manual/lang_frontend/test_separate_reasoning_execution.py :L18-L42](../../../../OSS/sglang/test/manual/lang_frontend/test_separate_reasoning_execution.py#L18-L42) | .py | doc: Tests for the execution of separate_reasoning functionality in sglang. defines: create_daemon_event, MockReasoningParser, TestSeparateReasoningExecution |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
