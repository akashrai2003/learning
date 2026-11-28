# Kernel package: plugin_kernels

**Scope:** python/sglang/kernels/plugin_kernels · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Kernel registry, architecture, numeric and plugin support defines dispatch and compatibility for SRT callers.

## How the files collaborate

The control plane connects operation specifications and capability checks to backend selection and call logging. Trace a real SRT caller through the selector to an implementation and verify that optional imports and unsupported-device errors remain lazy and actionable.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/plugin_kernels/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/plugin_kernels/README.md#L1-L25) | .md | Headings: `plugin_kernels` — plugin kernel backend; Layout; How a plugin runs; Operators |
| [python/sglang/kernels/plugin_kernels/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/kernels/plugin_kernels/__init__.py#L1-L6) | .py | doc: Plugin kernel backend (``KernelBackend.PLUGIN``). |
| [python/sglang/kernels/plugin_kernels/amd/__init__.py :L1-L2](../../../../OSS/sglang/python/sglang/kernels/plugin_kernels/amd/__init__.py#L1-L2) | .py | doc: The contract an AMD monokernel plugin implements (``spec``); SGLang's |
| [python/sglang/kernels/plugin_kernels/amd/spec.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/plugin_kernels/amd/spec.py#L23-L47) | .py | doc: Lazy plugin registration and model-specific monokernel contracts. defines: Feature, StepMetadata, DeviceLimits, Requirements, NumericsKind, Numerics, ShapeKey, BuildContext … |
| [python/sglang/kernels/plugin_kernels/nvidia/__init__.py :L1-L2](../../../../OSS/sglang/python/sglang/kernels/plugin_kernels/nvidia/__init__.py#L1-L2) | .py | doc: The contract an NVIDIA megakernel plugin implements (``spec``); SGLang's |
| [python/sglang/kernels/plugin_kernels/nvidia/spec.py :L40-L64](../../../../OSS/sglang/python/sglang/kernels/plugin_kernels/nvidia/spec.py#L40-L64) | .py | doc: Megakernel spec contract and the lazy per-architecture registry. defines: Feature, Requirements, NumericsKind, Numerics, BuildContext, Step, VocabShardView, ShardedLogitsView … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
