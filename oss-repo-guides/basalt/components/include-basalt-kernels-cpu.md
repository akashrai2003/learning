# Include / Basalt / Kernels / CPU

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 14

## Responsibility and boundaries

Kernel implementation and interfaces in `include/basalt/kernels/cpu`. Trace dispatch, packed input layout, launch geometry, output/rounding contract, parity reference and performance evidence.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/kernels/cpu/cpu_quota.hpp:L5`](../../../../OSS/basalt/include/basalt/kernels/cpu/cpu_quota.hpp#L5) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/cpu_quota.hpp#L5) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L5), `cgroup_cpu_quota` (L12). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/expert.hpp:L22`](../../../../OSS/basalt/include/basalt/kernels/cpu/expert.hpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/expert.hpp#L22) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L22), `ActQ` (L43), `CpuFeatures` (L54), `usable` (L60). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/expert_layout.hpp:L15`](../../../../OSS/basalt/include/basalt/kernels/cpu/expert_layout.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/expert_layout.hpp#L15) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L15), `ExpertLayout` (L17), `blob_bytes` (L26), `layer_offset` (L27). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/iq_avx2.hpp:L11`](../../../../OSS/basalt/include/basalt/kernels/cpu/iq_avx2.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/iq_avx2.hpp#L11) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L11), `quantize_q8_K_avx2` (L14), `iq256_supported` (L15), `iq256_gu_rows` (L17). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/iq_avx512.hpp:L8`](../../../../OSS/basalt/include/basalt/kernels/cpu/iq_avx512.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/iq_avx512.hpp#L8) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L8), `quantize_q8_K_avx512` (L11), `iq512_supported` (L12), `iq512_gu_rows` (L14). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/kq_avx1.hpp:L12`](../../../../OSS/basalt/include/basalt/kernels/cpu/kq_avx1.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/kq_avx1.hpp#L12) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L12), `bf16_rows_dot_multi_avx1` (L16). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/kq_avx2.hpp:L9`](../../../../OSS/basalt/include/basalt/kernels/cpu/kq_avx2.hpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/kq_avx2.hpp#L9) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L9), `kq256_supported` (L12), `kq256_gu_rows` (L14), `kq256_rows` (L17). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/mxfp4_avx2.hpp:L10`](../../../../OSS/basalt/include/basalt/kernels/cpu/mxfp4_avx2.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/mxfp4_avx2.hpp#L10) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L10), `mxfp4_256_fits` (L15), `mxfp4_256_gu_rows` (L18), `mxfp4_256_down_rows` (L22). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/native_expert.hpp:L14`](../../../../OSS/basalt/include/basalt/kernels/cpu/native_expert.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/native_expert.hpp#L14) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L14), `NativeFmt` (L25), `native_fmt` (L46), `native_quant_act` (L50). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/neon.hpp:L13`](../../../../OSS/basalt/include/basalt/kernels/cpu/neon.hpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/neon.hpp#L13) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L13), `q2_0_gguf_rows_multi_neon` (L19), `act_quant_q8_1_neon` (L22), `router_q4_dot_neon` (L26). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/nvfp4_avx2.hpp:L10`](../../../../OSS/basalt/include/basalt/kernels/cpu/nvfp4_avx2.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/nvfp4_avx2.hpp#L10) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L10), `nvfp4_256_fits` (L13), `nvfp4_256_gu_rows` (L16), `nvfp4_256_down_rows` (L19). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/nvfp4_avx512.hpp:L10`](../../../../OSS/basalt/include/basalt/kernels/cpu/nvfp4_avx512.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/nvfp4_avx512.hpp#L10) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L10), `nvfp4_512_fits` (L13), `nvfp4_512_gu_rows` (L16), `nvfp4_512_down_rows` (L19). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/pool.hpp:L37`](../../../../OSS/basalt/include/basalt/kernels/cpu/pool.hpp#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/pool.hpp#L37) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L37), `ExpertJobMulti` (L41), `physical_cores` (L62), `auto_pool_workers` (L68). Follow dispatch, data layout, launch/output contracts and parity evidence. |
| [`include/basalt/kernels/cpu/swiglu.hpp:L6`](../../../../OSS/basalt/include/basalt/kernels/cpu/swiglu.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/kernels/cpu/swiglu.hpp#L6) | Kernel implementation/interface with entry points `basalt::kernels::cpu` (L6), `SwiGlu` (L9), `swiglu` (L17). Follow dispatch, data layout, launch/output contracts and parity evidence. |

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

**Coverage ledger:** 14 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
