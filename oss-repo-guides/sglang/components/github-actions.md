# .github: actions

**Scope:** .github/actions · **Tracked files:** 9 · **Revision:** 0d311f2508d8

GitHub workflows, actions and policy files enforce automation; trace workflow triggers and secrets/permissions as configuration contracts.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [.github/actions/check-maintenance/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/check-maintenance/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, runs |
| [.github/actions/check-pr-test-health/action.test.cjs :L1-L25](../../../../OSS/sglang/.github/actions/check-pr-test-health/action.test.cjs#L1-L25) | .cjs | .cjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.github/actions/check-pr-test-health/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/check-pr-test-health/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, runs |
| [.github/actions/download-rust-ext/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/download-rust-ext/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, outputs, runs |
| [.github/actions/download-sgl-router/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/download-sgl-router/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, runs |
| [.github/actions/prefetch-hf-models/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/prefetch-hf-models/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, runs |
| [.github/actions/setup-amd-ci/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/setup-amd-ci/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, runs |
| [.github/actions/upload-cuda-coredumps/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/upload-cuda-coredumps/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, runs |
| [.github/actions/wait-for-jobs/action.yml :L1-L25](../../../../OSS/sglang/.github/actions/wait-for-jobs/action.yml#L1-L25) | .yml | Config sections/keys: name, description, inputs, outputs, runs |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
