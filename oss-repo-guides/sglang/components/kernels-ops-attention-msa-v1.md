# Kernel operation wrappers: attention/msa v1

**Scope:** python/sglang/kernels/ops/attention/msa_v1 · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/msa_v1/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/ops/attention/msa_v1/__init__.py#L1-L1) | .py | doc: Kernel wrappers for sparse attention quantized cache operations. |
| [python/sglang/kernels/ops/attention/msa_v1/decode_plan.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/ops/attention/msa_v1/decode_plan.py#L23-L47) | .py | doc: One-launch refresh of the per-step MSA-v1 decode-plan buffers. defines: _write_page_table_rows, _write_plan_lengths, _msa_v1_decode_plan_kernel, _check_int32, _check_decode_plan_buffer… |
| [python/sglang/kernels/ops/attention/msa_v1/flashinfer_decode.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/attention/msa_v1/flashinfer_decode.py#L18-L42) | .py | doc: MiniMax MSA's external Q8K8 backend with fixed decode buffers. defines: FlashInferQ8K8Decode |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
