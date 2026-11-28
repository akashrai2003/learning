# Src / Prefill / Mmq / Instances

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 20

## Responsibility and boundaries

Related repository files under `src/prefill/mmq/instances`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/prefill/mmq/instances/mmq_iq1_m.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq1_m.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq1_m.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq1_s.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq1_s.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq1_s.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq2_s.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq2_s.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq2_s.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq2_xs.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq2_xs.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq2_xs.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq2_xxs.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq2_xxs.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq2_xxs.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq3_s.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq3_s.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq3_s.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq3_xxs.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq3_xxs.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq3_xxs.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq4_nl.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq4_nl.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq4_nl.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_iq4_xs.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_iq4_xs.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_iq4_xs.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_mxfp4.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_mxfp4.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_mxfp4.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_nvfp4.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_nvfp4.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_nvfp4.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q2_0.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q2_0.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q2_0.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q2_k.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q2_k.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q2_k.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q3_k.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q3_k.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q3_k.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q4_k.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q4_k.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q4_k.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q5_0.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q5_0.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q5_0.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q5_1.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q5_1.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q5_1.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q5_k.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q5_k.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q5_k.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q6_k.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q6_k.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q6_k.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/instances/mmq_q8_0.cu:L1`](../../../../OSS/basalt/src/prefill/mmq/instances/mmq_q8_0.cu#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/instances/mmq_q8_0.cu#L1) | CUDA device implementation/helper. Trace its caller, layout, launch geometry, parity reference and benchmark. |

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

**Coverage ledger:** 20 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
