# Kernel operation wrappers: mm

**Scope:** python/sglang/kernels/ops/mm · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/mm/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/mm/__init__.py#L1-L25) | .py | doc: Multimodal input-processing kernels; implementations are imported lazily. |
| [python/sglang/kernels/ops/mm/process/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/kernels/ops/mm/process/__init__.py#L1-L6) | .py | doc: Multimodal input-processing kernels. |
| [python/sglang/kernels/ops/mm/process/image.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/mm/process/image.py#L10-L34) | .py | defines: _normalize_and_patchify_kernel, _normalize_and_patchify_torch, normalize_and_patchify |
| [python/sglang/kernels/ops/mm/process/lanczos.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/mm/process/lanczos.py#L13-L37) | .py | doc: GPU RGB Lanczos resize with optional crop and normalization. defines: _sinc, _coefficients, _normalization, _horizontal_lanczos, _vertical_lanczos, _normalize_rgb, lanczos_resize |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
