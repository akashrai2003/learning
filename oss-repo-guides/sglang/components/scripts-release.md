# scripts: release

**Scope:** scripts/release · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Build, CI, release and repository maintenance workflows encode project assumptions. Trace inputs, environment and generated outputs before changing them.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [scripts/release/README.md :L1-L25](../../../../OSS/sglang/scripts/release/README.md#L1-L25) | .md | Headings: Release Scripts; Scripts; `upload_zip_to_whl.sh`; `bump_sglang_version.py`; `bump_docs_install_version.py` |
| [scripts/release/bump_docs_install_version.py :L30-L54](../../../../OSS/sglang/scripts/release/bump_docs_install_version.py#L30-L54) | .py | defines: read_current_version, stale_versions, replace_version, main |
| [scripts/release/bump_flashinfer_version.py :L18-L42](../../../../OSS/sglang/scripts/release/bump_flashinfer_version.py#L18-L42) | .py | defines: read_current_flashinfer_version, replace_flashinfer_version, main |
| [scripts/release/bump_kernel_version.py :L9-L33](../../../../OSS/sglang/scripts/release/bump_kernel_version.py#L9-L33) | .py | defines: main |
| [scripts/release/bump_kernel_version_to_sglang.py :L16-L40](../../../../OSS/sglang/scripts/release/bump_kernel_version_to_sglang.py#L16-L40) | .py | doc: Bump SGLang's kernel dependencies to match the AOT source pyproject. defines: get_kernel_version_from_source, update_python_pyproject, update_engine_py, update_dockerfile, main |
| [scripts/release/bump_sgl_amd_mono_version.py :L15-L39](../../../../OSS/sglang/scripts/release/bump_sgl_amd_mono_version.py#L15-L39) | .py | doc: Pin sgl-amd-mono in python/pyproject_other.toml and report needs_bump to GitHub Actions. defines: resolve_commit, main |
| [scripts/release/check_kernel_version_to_sglang.py :L17-L41](../../../../OSS/sglang/scripts/release/check_kernel_version_to_sglang.py#L17-L41) | .py | doc: Check whether SGLang's kernel dependencies match the AOT source pyproject. defines: get_kernel_version_from_source, get_kernel_version_from_python_pyproject, get_kernel_version_from_en… |
| [scripts/release/commit_and_pr.sh :L1-L25](../../../../OSS/sglang/scripts/release/commit_and_pr.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/release/commit_and_pr_kernel_to_sglang.sh :L1-L25](../../../../OSS/sglang/scripts/release/commit_and_pr_kernel_to_sglang.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/release/commit_and_pr_sgl_amd_mono.sh :L1-L25](../../../../OSS/sglang/scripts/release/commit_and_pr_sgl_amd_mono.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/release/get_version_tag.py :L26-L50](../../../../OSS/sglang/scripts/release/get_version_tag.py#L26-L50) | .py | doc: Resolve the correct version tag for setuptools-scm. defines: parse_version_tuple, run_git, get_exact_version_tag, get_latest_version_tag_describe, get_version_describe, get_latest_vers… |
| [scripts/release/prepare_sglang_wheel.py :L33-L57](../../../../OSS/sglang/scripts/release/prepare_sglang_wheel.py#L33-L57) | .py | doc: Repair an SGLang wheel and smoke-test its production Rust TreeCore. defines: _single_wheel, _metadata, _smoke_test_tree_core, _write_github_outputs, main |
| [scripts/release/test_utils.py :L9-L33](../../../../OSS/sglang/scripts/release/test_utils.py#L9-L33) | .py | defines: TestVersionUtils |
| [scripts/release/update_others_whl_index.py :L15-L39](../../../../OSS/sglang/scripts/release/update_others_whl_index.py#L15-L39) | .py | defines: parse_args, update_root_index, update_others_index, main |
| [scripts/release/upload_zip_to_whl.sh :L1-L25](../../../../OSS/sglang/scripts/release/upload_zip_to_whl.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/release/utils.py :L8-L32](../../../../OSS/sglang/scripts/release/utils.py#L8-L32) | .py | defines: normalize_version, validate_version, parse_version, compare_versions, get_repo_root, read_current_version, replace_in_file, bump_version |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
