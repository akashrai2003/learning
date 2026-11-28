# SRT rust extensions

**Scope:** python/sglang/srt/rust_extensions · **Tracked files:** 3 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/rust_extensions/__init__.py :L1-L5](../../../../OSS/sglang/python/sglang/srt/rust_extensions/__init__.py#L1-L5) | .py | doc: Loading support for SGLang's optional Rust extension modules. |
| [python/sglang/srt/rust_extensions/loader.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/rust_extensions/loader.py#L49-L73) | .py | doc: Load bundled Rust extensions or build them from an SGLang source tree. defines: _CrateSpec, _BuildContext, load_rust_extension, _import_bundled_extension, _discover_crate, _build_conte… |
| [python/sglang/srt/rust_extensions/torch_build.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/rust_extensions/torch_build.py#L20-L44) | .py | doc: Build settings for Rust extensions that link against the active PyTorch. defines: TorchBuildConfiguration, torch_build_configuration |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
