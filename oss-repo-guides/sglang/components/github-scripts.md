# .github: scripts

**Scope:** .github/scripts · **Tracked files:** 3 · **Revision:** 0d311f2508d8

GitHub workflows, actions and policy files enforce automation; trace workflow triggers and secrets/permissions as configuration contracts.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [.github/scripts/ci-labels.cjs :L1-L25](../../../../OSS/sglang/.github/scripts/ci-labels.cjs#L1-L25) | .cjs | .cjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.github/scripts/pr-check-comment.cjs :L1-L25](../../../../OSS/sglang/.github/scripts/pr-check-comment.cjs#L1-L25) | .cjs | .cjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.github/scripts/pr-title.test.cjs :L1-L25](../../../../OSS/sglang/.github/scripts/pr-title.test.cjs#L1-L25) | .cjs | .cjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
