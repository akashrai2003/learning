# Repository root files

**Scope:** repository root · **Tracked files:** 10 · **Revision:** 0d311f2508d8

License, project entry documentation and repository-wide configuration set the project identity and shared developer conventions; package/build manifests remain with their owning packages.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [.codespellrc :L1-L3](../../../../OSS/sglang/.codespellrc#L1-L3) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.coveragerc :L1-L16](../../../../OSS/sglang/.coveragerc#L1-L16) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.dockerignore :L1-L25](../../../../OSS/sglang/.dockerignore#L1-L25) | [none] | Tracked symlink to .gitignore; follows the shared repository instruction directory. |
| [.git-blame-ignore-revs :L1-L5](../../../../OSS/sglang/.git-blame-ignore-revs#L1-L5) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.gitignore :L1-L25](../../../../OSS/sglang/.gitignore#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.isort.cfg :L1-L4](../../../../OSS/sglang/.isort.cfg#L1-L4) | .cfg | .cfg file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [.pre-commit-config.yaml :L1-L25](../../../../OSS/sglang/.pre-commit-config.yaml#L1-L25) | .yaml | Config sections/keys: default_stages, exclude, repos |
| [CODE_OF_CONDUCT.md :L1-L25](../../../../OSS/sglang/CODE_OF_CONDUCT.md#L1-L25) | .md | Headings: Code of Conduct; Our Pledge; Our Standards; Our Responsibilities; Scope |
| [LICENSE :L1-L25](../../../../OSS/sglang/LICENSE#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [README.md :L1-L25](../../../../OSS/sglang/README.md#L1-L25) | .md | Headings: SGLang: Fast inference for LLMs and multimodal models; Get Started; Supported Hardware; SGL Ecosystem; Development and Contributing |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
