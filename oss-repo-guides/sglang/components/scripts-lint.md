# scripts: lint

**Scope:** scripts/lint · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Build, CI, release and repository maintenance workflows encode project assumptions. Trace inputs, environment and generated outputs before changing them.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [scripts/lint/check_dockerfile_wheel_pins.py :L31-L55](../../../../OSS/sglang/scripts/lint/check_dockerfile_wheel_pins.py#L31-L55) | .py | doc: Check that Dockerfiles building pinned wheels from source use the pinned versions. defines: arg_defaults, main |
| [scripts/lint/check_indirect_imports.py :L31-L55](../../../../OSS/sglang/scripts/lint/check_indirect_imports.py#L31-L55) | .py | doc: Pre-commit hook: reject importing a name through a module that only imports it. defines: _module_path, _module_name, _resolve, _top_level, _module_info, _declares, _import_froms, check… |
| [scripts/lint/check_no_bare_pytest_main.py :L11-L35](../../../../OSS/sglang/scripts/lint/check_no_bare_pytest_main.py#L11-L35) | .py | defines: is_main_guard, is_pytest_main_call, is_exit_call, assigned_names, exited_names, propagates_exit_code, runtime_nodes, find_bare_pytest_main … |
| [scripts/lint/check_no_registered_tests_in_package.py :L39-L63](../../../../OSS/sglang/scripts/lint/check_no_registered_tests_in_package.py#L39-L63) | .py | doc: Pre-commit hook: reject CI-registered tests that live inside the importable defines: main |
| [scripts/lint/check_opt_in_ci_tiers.py :L38-L62](../../../../OSS/sglang/scripts/lint/check_opt_in_ci_tiers.py#L38-L62) | .py | doc: Check that scripts/ci/opt_in_ci_tiers.json matches the workflows it names. defines: gate_labels, jobs_ignoring_opt_in, refires_on_labeled, main |
| [scripts/lint/check_registered_tests.py :L35-L59](../../../../OSS/sglang/scripts/lint/check_registered_tests.py#L35-L59) | .py | doc: Pre-commit hook: validate CI registry calls under test/registered/. defines: _ci_text, _defines_testcase, _main_runs_tests, _contains_call, taxonomy_errors, _load_module, main |
| [scripts/lint/check_rust_ext_cache_prefix.py :L24-L48](../../../../OSS/sglang/scripts/lint/check_rust_ext_cache_prefix.py#L24-L48) | .py | doc: Check that the rust-ext cache key stays in sync across its sites. defines: hashed_inputs, main |
| [scripts/lint/check_srt_utils_imports.py :L41-L65](../../../../OSS/sglang/scripts/lint/check_srt_utils_imports.py#L41-L65) | .py | doc: Pre-commit hook: sglang.srt.utils is the bottom layer of srt, so its modules defines: _is_type_checking, _module_level_imports, _is_allowed, _sglang_utils_import_lines, _check_sglang_u… |
| [scripts/lint/check_workflow_job_names.py :L27-L51](../../../../OSS/sglang/scripts/lint/check_workflow_job_names.py#L27-L51) | .py | doc: Check that required status check job names are unique across workflows. defines: main |
| [scripts/lint/sort_cookbook_sidebar.py :L23-L47](../../../../OSS/sglang/scripts/lint/sort_cookbook_sidebar.py#L23-L47) | .py | doc: Keep the vendor groups in the Cookbook sidebar sorted alphabetically. defines: sort_key, iter_family_sections, sort_sections, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
