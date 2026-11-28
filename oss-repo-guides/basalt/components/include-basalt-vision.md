# Include / Basalt / Vision

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Related repository files under `include/basalt/vision`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/vision/encoder_cpu.hpp:L15`](../../../../OSS/basalt/include/basalt/vision/encoder_cpu.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/encoder_cpu.hpp#L15) | C/C++ declaration or implementation with entry points `basalt::vision` (L15), `CpuEncoder` (L21), `init` (L24), `encode` (L29). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/encoder_cuda.hpp:L14`](../../../../OSS/basalt/include/basalt/vision/encoder_cuda.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/encoder_cuda.hpp#L14) | C/C++ declaration or implementation with entry points `basalt::vision` (L14), `CudaEncoder` (L16), `init` (L24), `stage` (L31). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/encoder_region.hpp:L10`](../../../../OSS/basalt/include/basalt/vision/encoder_region.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/encoder_region.hpp#L10) | C/C++ declaration or implementation with entry points `basalt::vision` (L10), `RegionLender` (L14), `EncoderRegion` (L22), `set_lender` (L29). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/ffmpeg_abi.hpp:L15`](../../../../OSS/basalt/include/basalt/vision/ffmpeg_abi.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/ffmpeg_abi.hpp#L15) | C/C++ declaration or implementation with entry points `basalt::vision::ff` (L15), `AVFormatContext` (L17), `AVStream` (L18), `AVCodec` (L19). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/ffmpeg_api.hpp:L15`](../../../../OSS/basalt/include/basalt/vision/ffmpeg_api.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/ffmpeg_api.hpp#L15) | C/C++ declaration or implementation with entry points `basalt::vision` (L15), `Ffmpeg` (L17), `error_text` (L66), `load_ffmpeg` (L71). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/mmproj.hpp:L15`](../../../../OSS/basalt/include/basalt/vision/mmproj.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/mmproj.hpp#L15) | C/C++ declaration or implementation with entry points `basalt::vision` (L15), `TensorRef` (L17), `elems` (L23), `Hparams` (L26). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/mrope_positions.hpp:L13`](../../../../OSS/basalt/include/basalt/vision/mrope_positions.hpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/mrope_positions.hpp#L13) | C/C++ declaration or implementation with entry points `basalt::vision` (L13), `MediaGrid` (L15), `mrope_positions` (L22). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/preprocess.hpp:L14`](../../../../OSS/basalt/include/basalt/vision/preprocess.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/preprocess.hpp#L14) | C/C++ declaration or implementation with entry points `basalt::vision` (L14), `Image` (L16), `Geometry` (L21), `Size` (L28). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/vision/video.hpp:L17`](../../../../OSS/basalt/include/basalt/vision/video.hpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/vision/video.hpp#L17) | C/C++ declaration or implementation with entry points `basalt::vision` (L17), `VideoOptions` (L19), `sample_indices` (L35), `fit_video` (L40). Read callers and nearest tests to recover its full contract. |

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
