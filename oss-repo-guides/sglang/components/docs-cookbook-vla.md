# Documentation: cookbook/vla

**Scope:** docs/cookbook/vla · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/cookbook/vla/FLUX/FLUX-3-Action.mdx :L8-L32](../../../../OSS/sglang/docs/cookbook/vla/FLUX/FLUX-3-Action.mdx#L8-L32) | .mdx | Headings: 1. Model Introduction; 2. Installation; 3. Model Deployment; 3.1 Multi-GPU; 3.2 Action Request Schema |
| [docs/cookbook/vla/OpenPI/Pi0.5.mdx :L15-L39](../../../../OSS/sglang/docs/cookbook/vla/OpenPI/Pi0.5.mdx#L15-L39) | .mdx | Headings: 1. Model Introduction; 2. Installation; 3. Model Deployment; 3.1 Action Request Schema; 4. API Usage |
| [docs/cookbook/vla/Runway/Praxis-1.mdx :L8-L32](../../../../OSS/sglang/docs/cookbook/vla/Runway/Praxis-1.mdx#L8-L32) | .mdx | Headings: 1. Model Introduction; 2. Installation; 3. Model Deployment; 3.1 Multi-GPU; 3.2 Action Request Schema |
| [docs/cookbook/vla/intro.mdx :L16-L40](../../../../OSS/sglang/docs/cookbook/vla/intro.mdx#L16-L40) | .mdx | Headings: OpenPI; FLUX; Runway |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
