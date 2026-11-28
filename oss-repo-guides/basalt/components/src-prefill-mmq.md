# Src / Prefill / Mmq

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 10

## Responsibility and boundaries

Related repository files under `src/prefill/mmq`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/prefill/mmq/mma.cuh:L13`](../../../../OSS/basalt/src/prefill/mmq/mma.cuh#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mma.cuh#L13) | CUDA device implementation/helper with entry points `ggml_cuda_mma` (L13), `tile` (L16), `get_i` (L23), `constexpr` (L24). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/mmq.cuh:L17`](../../../../OSS/basalt/src/prefill/mmq/mmq.cuh#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mmq.cuh#L17) | CUDA device implementation/helper with entry points `void` (L17), `mmq_q8_1_ds_layout` (L25), `block_q8_1_mmq` (L33), `mmq_get_q8_1_ds_layout` (L57). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/mmq_common.cuh:L52`](../../../../OSS/basalt/src/prefill/mmq/mmq_common.cuh#L52) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mmq_common.cuh#L52) | CUDA device implementation/helper with entry points `ggml_cuda_get_device` (L52), `ggml_cuda_func_load` (L54), `ggml_cuda_get_physical_warp_size` (L66), `ggml_cuda_get_max_cpy_bytes` (L71). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/mmq_config.cuh:L9`](../../../../OSS/basalt/src/prefill/mmq/mmq_config.cuh#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mmq_config.cuh#L9) | CUDA device implementation/helper with entry points `ggml_cuda_mmq_get_config` (L9), `ggml_cuda_mmq_config` (L350). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/mmq_host.cu:L20`](../../../../OSS/basalt/src/prefill/mmq/mmq_host.cu#L20) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mmq_host.cu#L20) | CUDA device implementation/helper with entry points `ggml_cuda_get_device` (L20), `ggml_cuda_func_load` (L26), `ggml_cuda_info` (L44), `CachingPool` (L70). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/mmq_load_tiles.cuh:L13`](../../../../OSS/basalt/src/prefill/mmq/mmq_load_tiles.cuh#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mmq_load_tiles.cuh#L13) | CUDA device implementation/helper with entry points `ggml_cuda_mmq_load_tiles_q2_0` (L13), `ggml_cuda_mmq_load_tiles_q8_0` (L79), `ggml_cuda_mmq_load_tiles_iq1_s` (L130), `ggml_cuda_mmq_load_tiles_iq1_m` (L179). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/mmq_vec_dot.cuh:L15`](../../../../OSS/basalt/src/prefill/mmq/mmq_vec_dot.cuh#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/mmq_vec_dot.cuh#L15) | CUDA device implementation/helper with entry points `ggml_cuda_mmq_vec_dot_q8_0_q8_1_mma` (L15), `ggml_cuda_mmq_vec_dot_q8_1_q8_1_mma` (L95), `ggml_cuda_mmq_vec_dot_q2_K_q8_1_mma` (L171), `ggml_cuda_mmq_vec_dot_q8_0_16_q8_1_mma` (L294). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/quantize.cu:L9`](../../../../OSS/basalt/src/prefill/mmq/quantize.cu#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/quantize.cu#L9) | CUDA device implementation/helper with entry points `mmq_q8_clamp` (L9), `quantize_mmq_q8_1` (L18), `constexpr` (L64), `quantize_mmq_q8_1_cuda` (L110). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/quantize.cuh:L17`](../../../../OSS/basalt/src/prefill/mmq/quantize.cuh#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/quantize.cuh#L17) | CUDA device implementation/helper with entry points `quantize_mmq_q8_1_cuda` (L17). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/mmq/vecdotq.cuh:L12`](../../../../OSS/basalt/src/prefill/mmq/vecdotq.cuh#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/mmq/vecdotq.cuh#L12) | CUDA device implementation/helper with entry points `get_int_b2` (L12), `get_int_b1` (L21), `get_int_b4` (L32), `get_int_from_table_16` (L39). Trace its caller, layout, launch geometry, parity reference and benchmark. |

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

**Coverage ledger:** 10 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
