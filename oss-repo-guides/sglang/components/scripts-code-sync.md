# scripts: code sync

**Scope:** scripts/code_sync · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build, CI, release and repository maintenance workflows encode project assumptions. Trace inputs, environment and generated outputs before changing them.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [scripts/code_sync/check_commits.py :L45-L69](../../../../OSS/sglang/scripts/code_sync/check_commits.py#L45-L69) | .py | doc: List commits in the private repo that need to be synced to the OSS repo. defines: CommitInfo, check_dependencies, get_repo_root, get_repo_from_origin, get_default_oss_repo_path, ensure… |
| [scripts/code_sync/copy_from_oss.py :L47-L71](../../../../OSS/sglang/scripts/code_sync/copy_from_oss.py#L47-L71) | .py | doc: Sync code from OSS repo to the local repo and open a PR if changes exist. defines: check_dependencies, checkout_main, get_source_folder, sync_directories, check_for_changes, create_and… |
| [scripts/code_sync/copy_to_oss.py :L48-L72](../../../../OSS/sglang/scripts/code_sync/copy_to_oss.py#L48-L72) | .py | doc: Sync a specific commit from the local private repo to the OSS upstream and open a PR. defines: get_commit_info, check_dependencies, create_filtered_patch, get_oss_repo, _apply_patch, a… |
| [scripts/code_sync/guideline.md :L1-L25](../../../../OSS/sglang/scripts/code_sync/guideline.md#L1-L25) | .md | Headings: Sync Code Between OSS and Private Fork; Principals; How to sync the code bidirectionally; Action A: Copy code from OSS to private; Action B: Copy diff from private to OSS |
| [scripts/code_sync/install_github_cli.sh :L1-L18](../../../../OSS/sglang/scripts/code_sync/install_github_cli.sh#L1-L18) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/code_sync/utils.py :L38-L62](../../../../OSS/sglang/scripts/code_sync/utils.py#L38-L62) | .py | doc: Shared constants and helpers for code-sync scripts. defines: write_github_step_summary, get_last_sync_commit, find_latest_oss_sync_commit |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
