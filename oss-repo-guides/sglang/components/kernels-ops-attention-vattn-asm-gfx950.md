# Kernel operation wrappers: attention/vattn asm gfx950

**Scope:** python/sglang/kernels/ops/attention/vattn_asm_gfx950 · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/vattn_asm_gfx950/__init__.py :L40-L64](../../../../OSS/sglang/python/sglang/kernels/ops/attention/vattn_asm_gfx950/__init__.py#L40-L64) | .py | doc: Hand-written gfx950 (MI35x) assembly attention for EAGLE/MTP verify, draft defines: AsmKernelUnavailable, VattnKernelArgs, VredKernelArgs, _declared_kernarg_size, _Kernel, _clang, asm_… |
| [python/sglang/kernels/ops/attention/vattn_asm_gfx950/vattn3_core.s :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/attention/vattn_asm_gfx950/vattn3_core.s#L1-L25) | .s | .s file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/ops/attention/vattn_asm_gfx950/vred.s :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/attention/vattn_asm_gfx950/vred.s#L1-L25) | .s | .s file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
