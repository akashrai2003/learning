# Registered tests: kernels/ops/mm

**Scope:** test/registered/kernels/ops/mm · **Tracked files:** 2 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/mm/test_image.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/mm/test_image.py#L18-L42) | .py | doc: Image normalization and patchification parity. defines: TestImagePatchify |
| [test/registered/kernels/ops/mm/test_lanczos.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/mm/test_lanczos.py#L17-L41) | .py | doc: Numerical and storage-lifetime checks for GPU RGB Lanczos preprocessing. defines: pillow_reference, TestLanczosPreprocess |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
