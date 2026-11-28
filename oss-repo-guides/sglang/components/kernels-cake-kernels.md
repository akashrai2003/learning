# Kernel package: cake_kernels

**Scope:** python/sglang/kernels/cake_kernels · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Kernel registry, architecture, numeric and plugin support defines dispatch and compatibility for SRT callers.

## How the files collaborate

The control plane connects operation specifications and capability checks to backend selection and call logging. Trace a real SRT caller through the selector to an implementation and verify that optional imports and unsupported-device errors remain lazy and actionable.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/cake_kernels/README.md :L1-L22](../../../../OSS/sglang/python/sglang/kernels/cake_kernels/README.md#L1-L22) | .md | Headings: Cake kernels |
| [python/sglang/kernels/cake_kernels/__init__.py :L1-L5](../../../../OSS/sglang/python/sglang/kernels/cake_kernels/__init__.py#L1-L5) | .py | doc: Lazy adapters for Cake-generated kernels distributed by FlashInfer. |
| [python/sglang/kernels/cake_kernels/sampling.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/cake_kernels/sampling.py#L14-L38) | .py | doc: Blackwell Cake softmax through FlashInfer's public API. defines: _device_supported, supports_softmax, softmax |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
