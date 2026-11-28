# Tests / Models / Qwen4Exp / Prefill

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Regression tests/fixtures in `tests/models/qwen4exp/prefill`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/models/qwen4exp/prefill/gdn_chunk_parity.cu:L31`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/gdn_chunk_parity.cu#L31) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/gdn_chunk_parity.cu#L31) | Regression test/support source with entry points `ck` (L31), `warp_sum` (L37), `gdn_cp4` (L44), `volatile` (L45). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_fp4_test.cpp:L42`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_fp4_test.cpp#L42) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_fp4_test.cpp#L42) | Regression test/support source with entry points `mmq` (L42), `fp4` (L43), `ck` (L49), `Dev` (L53). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_fused_iq_test.cpp:L41`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_fused_iq_test.cpp#L41) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_fused_iq_test.cpp#L41) | Regression test/support source with entry points `mmq` (L41), `fused` (L42), `ck` (L46), `Dev` (L50). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_fused_moe_test.cpp:L32`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_fused_moe_test.cpp#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_fused_moe_test.cpp#L32) | Regression test/support source with entry points `mmq` (L32), `fused` (L33), `ck` (L39), `Dev` (L43). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_hc_up_mix_test.cpp:L27`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_hc_up_mix_test.cpp#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_hc_up_mix_test.cpp#L27) | Regression test/support source with entry points `P` (L27), `K` (L28), `bf16` (L34), `f32` (L39). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_layout_test.cpp:L25`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_layout_test.cpp#L25) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_layout_test.cpp#L25) | Regression test/support source with entry points `cpu` (L25), `load_layout` (L30), `cpu::expert_layout_load_text` (L44), `main` (L48). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_mmq_kq_test.cpp:L38`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_mmq_kq_test.cpp#L38) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_mmq_kq_test.cpp#L38) | Regression test/support source with entry points `mmq` (L38), `ck` (L42), `Dev` (L46), `as` (L52). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_pinned_copy_test.cpp:L12`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_pinned_copy_test.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_pinned_copy_test.cpp#L12) | Regression test/support source with entry points `Routing` (L12), `skip` (L22), `main` (L42). Pair its setup/assertions with the production path. |
| [`tests/models/qwen4exp/prefill/prefill_route_count_test.cpp:L15`](../../../../OSS/basalt/tests/models/qwen4exp/prefill/prefill_route_count_test.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen4exp/prefill/prefill_route_count_test.cpp#L15) | Regression test/support source with entry points `main` (L15), `rng` (L19), `id` (L20), `want` (L27). Pair its setup/assertions with the production path. |

## Study path

1. Write the input/output and state/resource this component owns.
2. Trace one representative call through the next owner; include failures, cancellation, buffer lifetime and async completion.
3. Pair implementation with the nearest tests/fixtures and build target. For CUDA, record the reference, model geometry, parity result and benchmark required by the contributor guide.
4. Return to the [repository traversal](../README.md) and connect this component to model load, prompt/prefill, decode, sampling and response.

## Questions to answer

- Which invariants does this component promise to its caller?
- Who owns each buffer, model state, stream, cache entry or protocol message before and after the call?
- What happens for unsupported geometry/device, missing memory, malformed input, cancellation or partial failure?
- Which regression check protects the contract, and which end-to-end quality/performance check would be needed for a numerical or speed change?

**Coverage ledger:** 9 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
