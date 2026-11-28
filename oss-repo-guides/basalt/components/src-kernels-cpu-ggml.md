# Src / Kernels / CPU / GGML

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Kernel implementation and interfaces in `src/kernels/cpu/ggml`. Trace dispatch, packed input layout, launch geometry, output/rounding contract, parity reference and performance evidence.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/kernels/cpu/ggml/ggml_cpu_dispatch.cpp:L8`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_cpu_dispatch.cpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_cpu_dispatch.cpp#L8) | Kernel implementation/interface with entry points `ggml_get_type_traits_cpu` (L8), `cpu` (L9), `constexpr` (L10), `ggml_mxfp8_q8_0_prep` (L22). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`src/kernels/cpu/ggml/ggml_cpu_dots.c:L24`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_cpu_dots.c#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_cpu_dots.c#L24) | Kernel implementation/interface with entry points `ggml_cpu_fp16_to_fp32` (L24), `_mm_cvtss_f32` (L25), `ggml_cpu_fp32_to_fp16` (L28), `quantize_row_q8_K_ref` (L36). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`src/kernels/cpu/ggml/ggml_cpu_dots_neon.c:L31`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_cpu_dots_neon.c#L31) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_cpu_dots_neon.c#L31) | Kernel implementation/interface with entry points `neon_fp16_to_fp32` (L31), `vgetq_lane_f32` (L32), `neon_fp32_to_fp16` (L34), `vget_lane_u16` (L35). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`src/kernels/cpu/ggml/ggml_impl.h:L29`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_impl.h#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_impl.h#L29) | Kernel implementation/interface with entry points `fp32_from_bits` (L29), `fp32_to_bits` (L38), `ggml_compute_fp16_to_fp32` (L47), `ggml_compute_fp32_to_fp16` (L70). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`src/kernels/cpu/ggml/ggml_mxfp8_neon.inc:L47`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_mxfp8_neon.inc#L47) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_mxfp8_neon.inc#L47) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`src/kernels/cpu/ggml/ggml_nvfp4_neon.inc:L7`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_nvfp4_neon.inc#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_nvfp4_neon.inc#L7) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`src/kernels/cpu/ggml/ggml_quants.c:L21`](../../../../OSS/basalt/src/kernels/cpu/ggml/ggml_quants.c#L21) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/ggml_quants.c#L21) | Kernel implementation/interface with entry points `quantize_row_q2_0_ref` (L21), `quantize_row_q5_0_ref` (L59), `quantize_row_q5_1_ref` (L103), `quantize_row_q8_0_ref` (L148). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`src/kernels/cpu/ggml/neon_head.c.in:L31`](../../../../OSS/basalt/src/kernels/cpu/ggml/neon_head.c.in#L31) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/neon_head.c.in#L31) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`src/kernels/cpu/ggml/neon_tail.c.in:L28`](../../../../OSS/basalt/src/kernels/cpu/ggml/neon_tail.c.in#L28) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/kernels/cpu/ggml/neon_tail.c.in#L28) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |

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
