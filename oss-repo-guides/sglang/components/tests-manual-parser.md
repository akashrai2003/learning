# Manual tests: parser

**Scope:** test/manual/parser · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/parser/gen_inkling_tmlv0_golden.py :L23-L47](../../../../OSS/sglang/test/manual/parser/gen_inkling_tmlv0_golden.py#L23-L47) | .py | doc: Regenerate inkling_tmlv0_golden.json from tml-renderers alone (no sglang code). defines: flatten, tool_choice_instruction, reference_prompt, call, function_tool, prompt, image_prompt, … |
| [test/manual/parser/test_glm53_checkpoint_template.py :L36-L60](../../../../OSS/sglang/test/manual/parser/test_glm53_checkpoint_template.py#L36-L60) | .py | doc: GLM-5.3 / GLM-5.3-Flash Python chat templates against the checkpoints' Jinja. defines: TestAgainstCheckpointTemplates |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
