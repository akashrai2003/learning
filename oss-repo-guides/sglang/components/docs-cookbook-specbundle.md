# Documentation: cookbook/specbundle

**Scope:** docs/cookbook/specbundle · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/cookbook/specbundle/specbundle_usage.mdx :L9-L33](../../../../OSS/sglang/docs/cookbook/specbundle/specbundle_usage.mdx#L9-L33) | .mdx | Headings: About SpecBundle; Installation; Usage; Launch SGLang Server with SpecBundle models; Use SpecBundle to compare the performance of Speculative Decoding draft models |
| [docs/cookbook/specbundle/supported_models.mdx :L7-L31](../../../../OSS/sglang/docs/cookbook/specbundle/supported_models.mdx#L7-L31) | .mdx | Headings: [Released Models](https://huggingface.co/collections/lmsys/specbundle); Llama Series; Qwen Series; Qwen Coder Series; Ling Series |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
