# .github: root files

**Scope:** .github · **Tracked files:** 8 · **Revision:** 0d311f2508d8

GitHub workflows, actions and policy files enforce automation; trace workflow triggers and secrets/permissions as configuration contracts.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [.github/CI_PERMISSIONS.json :L1-L25](../../../../OSS/sglang/.github/CI_PERMISSIONS.json#L1-L25) | .json | JSON keys: 1pikachu, 842974287, AndyDai-nv, BJWang-ant, CaoE, Chen-0210, Chillee, Denji-kk, JonnyKong, Makcum888e, MeowMiaoJ, Prozac614 |
| [.github/CODEOWNERS :L1-L25](../../../../OSS/sglang/.github/CODEOWNERS#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.github/FOLDER_README.md :L1-L25](../../../../OSS/sglang/.github/FOLDER_README.md#L1-L25) | .md | Headings: Maintenance Tools; CI Permissions; Others |
| [.github/MAINTAINER.md :L1-L25](../../../../OSS/sglang/.github/MAINTAINER.md#L1-L25) | .md | Headings: SGLang Code Maintenance Model; Role Descriptions; Pull Request Merge Process; The List of Merge Oncalls and Reviewers; Scheduler |
| [.github/audit_permission.py :L43-L67](../../../../OSS/sglang/.github/audit_permission.py#L43-L67) | .py | doc: Audit GitHub repository collaborators with elevated access. defines: _request, paginate_list, collaborator_role, has_write_plus, role_sort_tier, fetch_display_name, parse_github_ts, is… |
| [.github/labeler.yml :L1-L25](../../../../OSS/sglang/.github/labeler.yml#L1-L25) | .yml | Config sections/keys: sgl-kernel, jit-kernel, documentation, dependencies, Multi-modal, diffusion, lora, quant, speculative-decoding, amd |
| [.github/pull_request_template.md :L6-L30](../../../../OSS/sglang/.github/pull_request_template.md#L6-L30) | .md | Headings: Motivation; Modifications; Accuracy Tests; Speed Tests and Profiling; Checklist |
| [.github/update_ci_permission.py :L71-L95](../../../../OSS/sglang/.github/update_ci_permission.py#L71-L95) | .py | doc: Update the CI permissions configuration file. defines: github_api_get, has_write_access, get_active_authors, load_existing_permissions, save_permissions, sort_permissions_file, compute… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
