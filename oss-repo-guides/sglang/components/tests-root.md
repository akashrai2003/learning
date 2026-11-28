# Test root and suite runner

**Scope:** test · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Test suite entrypoints and shared harness documentation connect registered tests to CI. Read test/README.md before adding registrations.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/README.md :L1-L25](../../../../OSS/sglang/test/README.md#L1-L25) | .md | Headings: Test and Continuous Integration (CI) System in SGLang; CI Pipeline Overview; Folder Organization; for unittest; for pytest |
| [test/lm_eval_configs/Qwen3.5-397B-A17B.yaml :L1-L13](../../../../OSS/sglang/test/lm_eval_configs/Qwen3.5-397B-A17B.yaml#L1-L13) | .yaml | Config sections/keys: model_name, tasks, limit, num_concurrent, num_fewshot, gen_kwargs, rtol |
| [test/pytest.ini :L1-L8](../../../../OSS/sglang/test/pytest.ini#L1-L8) | .ini | .ini file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [test/run_suite.py :L264-L288](../../../../OSS/sglang/test/run_suite.py#L264-L288) | .py | defines: _valid_suites_by_backend, validate_all_suites, warn_unknown_suites, pretty_print_tests, load_only_file_list, run_a_suite, _parse_timeout_override, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
