# Kernel operation wrappers: attention/helion

**Scope:** python/sglang/kernels/ops/attention/helion · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/helion/__init__.py :L1-L5](../../../../OSS/sglang/python/sglang/kernels/ops/attention/helion/__init__.py#L1-L5) | .py | doc: Helion attention kernels. |
| [python/sglang/kernels/ops/attention/helion/kda_decode.py :L67-L91](../../../../OSS/sglang/python/sglang/kernels/ops/attention/helion/kda_decode.py#L67-L91) | .py | doc: Helion implementation of SGLang's packed KDA decode contract. defines: _helion_fused_recurrent_kda_packed_decode_body, _select_decode_kernel, _is_power_of_two, validate_packed_decode_i… |
| [python/sglang/kernels/ops/attention/helion/kda_prefill.py :L46-L70](../../../../OSS/sglang/python/sglang/kernels/ops/attention/helion/kda_prefill.py#L46-L70) | .py | doc: Helion kernels for SGLang's Kimi Delta Attention prefill path. defines: _l2norm_qk, _activate_gate, _gate_cumsum_operands, gate_chunk_cumsum_operands, _intra_matrices_wide, _invert_low… |
| [python/sglang/kernels/ops/attention/helion/kda_replayssm.py :L182-L206](../../../../OSS/sglang/python/sglang/kernels/ops/attention/helion/kda_replayssm.py#L182-L206) | .py | doc: Helion ReplaySSM decode for Kimi Delta Attention. defines: _log_decay, _load_log_decay, _helion_fused_recurrent_kda_replayssm_decode_body, _select_replayssm_decode_kernel, helion_fused… |
| [python/sglang/kernels/ops/attention/helion/kda_verify.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/attention/helion/kda_verify.py#L20-L44) | .py | doc: Helion KDA verification with per-candidate state snapshots. defines: _kda_verify, helion_kda_verify |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
