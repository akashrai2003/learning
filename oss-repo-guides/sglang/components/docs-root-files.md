# Documentation: root-files

**Scope:** docs/root-files · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/.gitignore :L1-L25](../../../../OSS/sglang/docs/.gitignore#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/.mintignore :L1-L10](../../../../OSS/sglang/docs/.mintignore#L1-L10) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/AGENTS.md :L14-L38](../../../../OSS/sglang/docs/AGENTS.md#L14-L38) | .md | Headings: SGLang Mintlify documentation guide for agents; Non-negotiables; Source of truth hierarchy; Writing standards (SGLang-specific); Voice and structure |
| [docs/CONTRIBUTING.md :L3-L27](../../../../OSS/sglang/docs/CONTRIBUTING.md#L3-L27) | .md | Headings: Contribute to the documentation; How to contribute; Option 1: Edit directly on GitHub; Option 2: Local development; Writing guidelines |
| [docs/LICENSE :L1-L25](../../../../OSS/sglang/docs/LICENSE#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/README.md :L1-L25](../../../../OSS/sglang/docs/README.md#L1-L25) | .md | Headings: SGLang Documentation; Project structure; Local development; Prerequisites; Setup |
| [docs/custom.css :L1-L25](../../../../OSS/sglang/docs/custom.css#L1-L25) | .css | .css file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/docs.json :L1-L25](../../../../OSS/sglang/docs/docs.json#L1-L25) | .json | JSON keys: $schema, theme, name, seo, redirects, colors, background, fonts, favicon, navigation, logo, contextual |
| [docs/favicon.png](../../../../OSS/sglang/docs/favicon.png) | .png | Binary/data resource, 2,171 bytes; inspect its consuming code or fixture metadata. |
| [docs/index.mdx :L65-L89](../../../../OSS/sglang/docs/index.mdx#L65-L89) | .mdx | Headings: Get Started; News and latest blogs; Community and resources |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
