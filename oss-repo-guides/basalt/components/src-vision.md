# Src / Vision

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 16

## Responsibility and boundaries

Related repository files under `src/vision`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/vision/encoder_cpu.cpp:L14`](../../../../OSS/basalt/src/vision/encoder_cpu.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/encoder_cpu.cpp#L14) | C/C++ declaration or implementation with entry points `basalt::vision` (L14), `f16_round` (L18), `parallel_for` (L20), `gelu_erf` (L31). Read callers and nearest tests to recover its full contract. |
| [`src/vision/encoder_cuda.cu:L21`](../../../../OSS/basalt/src/vision/encoder_cuda.cu#L21) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/encoder_cuda.cu#L21) | CUDA device implementation/helper with entry points `basalt::vision` (L21), `probe_kernel` (L35), `probe_device` (L38), `current_context` (L50). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/vision/encoder_region.cpp:L6`](../../../../OSS/basalt/src/vision/encoder_region.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/encoder_region.cpp#L6) | C/C++ declaration or implementation with entry points `basalt::vision` (L6), `EncoderRegion::open` (L8), `EncoderRegion::drop` (L30), `EncoderRegion::release` (L38). Read callers and nearest tests to recover its full contract. |
| [`src/vision/ffmpeg_api.cpp:L10`](../../../../OSS/basalt/src/vision/ffmpeg_api.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/ffmpeg_api.cpp#L10) | C/C++ declaration or implementation with entry points `basalt::vision` (L10), `version_text` (L16), `std::to_string` (L17), `bind` (L21). Read callers and nearest tests to recover its full contract. |
| [`src/vision/gemm_cpu.cpp:L10`](../../../../OSS/basalt/src/vision/gemm_cpu.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/gemm_cpu.cpp#L10) | C/C++ declaration or implementation with entry points `basalt::vision` (L10), `bf16_round` (L14), `hsum` (L22), `_mm_cvtss_f32` (L26). Read callers and nearest tests to recover its full contract. |
| [`src/vision/gemm_cpu.hpp:L6`](../../../../OSS/basalt/src/vision/gemm_cpu.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/gemm_cpu.hpp#L6) | C/C++ declaration or implementation with entry points `basalt::vision` (L6), `gemm_bf16w` (L9), `gemm_bf16_avx512` (L11), `cpu_has_bf16` (L12). Read callers and nearest tests to recover its full contract. |
| [`src/vision/gemm_cpu_avx512.cpp:L14`](../../../../OSS/basalt/src/vision/gemm_cpu_avx512.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/gemm_cpu_avx512.cpp#L14) | C/C++ declaration or implementation with entry points `basalt::vision` (L14), `tile4` (L19), `cpu_has_bf16` (L48), `gemm_bf16_avx512` (L50). Read callers and nearest tests to recover its full contract. |
| [`src/vision/gemm_cpu_neon.cpp:L15`](../../../../OSS/basalt/src/vision/gemm_cpu_neon.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/gemm_cpu_neon.cpp#L15) | C/C++ declaration or implementation with entry points `basalt::vision` (L15), `bf16_round` (L19), `hsum` (L28), `vget_lane_f32` (L31). Read callers and nearest tests to recover its full contract. |
| [`src/vision/hy4_weights.hpp:L11`](../../../../OSS/basalt/src/vision/hy4_weights.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/hy4_weights.hpp#L11) | C/C++ declaration or implementation with entry points `basalt::vision::hy4` (L11), `bf16_of` (L13), `unbf16` (L20), `merge_matrix` (L29). Read callers and nearest tests to recover its full contract. |
| [`src/vision/mmproj.cpp:L11`](../../../../OSS/basalt/src/vision/mmproj.cpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/mmproj.cpp#L11) | C/C++ declaration or implementation with entry points `basalt::vision` (L11), `Cursor` (L15), `get` (L20), `str` (L27). Read callers and nearest tests to recover its full contract. |
| [`src/vision/mrope_positions.cpp:L6`](../../../../OSS/basalt/src/vision/mrope_positions.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/mrope_positions.cpp#L6) | C/C++ declaration or implementation with entry points `basalt::vision` (L6), `mrope_positions` (L8). Read callers and nearest tests to recover its full contract. |
| [`src/vision/preprocess.cpp:L18`](../../../../OSS/basalt/src/vision/preprocess.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/preprocess.cpp#L18) | C/C++ declaration or implementation with entry points `basalt::vision` (L18), `decode_image` (L20), `fit_size` (L62), `Taps` (L87). Read callers and nearest tests to recover its full contract. |
| [`src/vision/stb_image.h:L23`](../../../../OSS/basalt/src/vision/stb_image.h#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/stb_image.h#L23) | C/C++ declaration or implementation with entry points `progressive` (L23), `Barrett` (L83), `Schulz` (L84), `Dummer` (L85). Read callers and nearest tests to recover its full contract. |
| [`src/vision/video.cpp:L18`](../../../../OSS/basalt/src/vision/video.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/video.cpp#L18) | C/C++ declaration or implementation with entry points `basalt::vision` (L18), `nvdec_need` (L23), `sample_indices` (L27), `idx` (L33). Read callers and nearest tests to recover its full contract. |
| [`src/vision/vision_kernels.cu:L6`](../../../../OSS/basalt/src/vision/vision_kernels.cu#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/vision_kernels.cu#L6) | CUDA device implementation/helper with entry points `basalt::vision` (L6), `gelu_tanh` (L13), `axis_taps` (L18), `patch_pos` (L32). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/vision/vision_kernels.cuh:L14`](../../../../OSS/basalt/src/vision/vision_kernels.cuh#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/vision/vision_kernels.cuh#L14) | CUDA device implementation/helper with entry points `basalt::vision` (L14), `launch_embed_finish` (L17), `launch_rope_table` (L19), `launch_layernorm` (L21). Trace its caller, layout, launch geometry, parity reference and benchmark. |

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

**Coverage ledger:** 16 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
