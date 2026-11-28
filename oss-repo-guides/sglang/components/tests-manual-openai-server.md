# Manual tests: openai server

**Scope:** test/manual/openai_server · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/openai_server/features/test_cache_report.py :L15-L39](../../../../OSS/sglang/test/manual/openai_server/features/test_cache_report.py#L15-L39) | .py | defines: TestCacheReport |
| [test/manual/openai_server/features/test_continuous_usage_stats.py :L15-L39](../../../../OSS/sglang/test/manual/openai_server/features/test_continuous_usage_stats.py#L15-L39) | .py | defines: TestContinuousUsageStats |
| [test/manual/openai_server/features/test_structural_tag.py :L21-L45](../../../../OSS/sglang/test/manual/openai_server/features/test_structural_tag.py#L21-L45) | .py | doc: python3 -m unittest test.srt.openai_server.features.test_structural_tag defines: setup_class, TestStructuralTagXGrammarBackend |
| [test/manual/openai_server/function_call/test_tool_choice.py :L25-L49](../../../../OSS/sglang/test/manual/openai_server/function_call/test_tool_choice.py#L25-L49) | .py | doc: Test script for tool_choice functionality in SGLang defines: TestToolChoiceLlama32, TestToolChoiceQwen25, TestToolChoiceMistral, TestToolChoiceLfm2 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
