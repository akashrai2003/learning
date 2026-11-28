# Tests / Vision

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 11

## Responsibility and boundaries

Regression tests/fixtures in `tests/vision`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/vision/cls_encoder_parity.cpp:L36`](../../../../OSS/basalt/tests/vision/cls_encoder_parity.cpp#L36) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/cls_encoder_parity.cpp#L36) | Regression test/support source with entry points `rng` (L36), `verdict` (L38), `Gguf` (L45), `put` (L49). Pair its setup/assertions with the production path. |
| [`tests/vision/cpu_parity.cpp:L24`](../../../../OSS/basalt/tests/vision/cpu_parity.cpp#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/cpu_parity.cpp#L24) | Regression test/support source with entry points `read_f32` (L24), `f` (L25), `b` (L27), `main` (L33). Pair its setup/assertions with the production path. |
| [`tests/vision/cuda_parity.cu:L41`](../../../../OSS/basalt/tests/vision/cuda_parity.cu#L41) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/cuda_parity.cu#L41) | Regression test/support source with entry points `rng` (L41), `dev` (L46), `dev_empty` (L53), `host` (L60). Pair its setup/assertions with the production path. |
| [`tests/vision/ffmpeg_abi_test.cpp:L17`](../../../../OSS/basalt/tests/vision/ffmpeg_abi_test.cpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/ffmpeg_abi_test.cpp#L17) | Regression test/support source with entry points `ff` (L17), `main` (L19). Pair its setup/assertions with the production path. |
| [`tests/vision/ffmpeg_load_test.cpp:L16`](../../../../OSS/basalt/tests/vision/ffmpeg_load_test.cpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/ffmpeg_load_test.cpp#L16) | Regression test/support source with entry points `check` (L16), `main` (L22). Pair its setup/assertions with the production path. |
| [`tests/vision/hy4_encoder_parity.cpp:L34`](../../../../OSS/basalt/tests/vision/hy4_encoder_parity.cpp#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/hy4_encoder_parity.cpp#L34) | Regression test/support source with entry points `rng` (L34), `verdict` (L36), `Gguf` (L43), `put` (L47). Pair its setup/assertions with the production path. |
| [`tests/vision/mrope_positions_test.cpp:L14`](../../../../OSS/basalt/tests/vision/mrope_positions_test.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/mrope_positions_test.cpp#L14) | Regression test/support source with entry points `check` (L14), `Case` (L19), `main` (L27), `pos` (L48). Pair its setup/assertions with the production path. |
| [`tests/vision/pool_encoder_parity.cpp:L37`](../../../../OSS/basalt/tests/vision/pool_encoder_parity.cpp#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/pool_encoder_parity.cpp#L37) | Regression test/support source with entry points `rng` (L37), `verdict` (L39), `Gguf` (L46), `put` (L50). Pair its setup/assertions with the production path. |
| [`tests/vision/preprocess_limit_test.cpp:L17`](../../../../OSS/basalt/tests/vision/preprocess_limit_test.cpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/preprocess_limit_test.cpp#L17) | Regression test/support source with entry points `crc32` (L17), `adler32` (L30), `Writer` (L39), `be32` (L42). Pair its setup/assertions with the production path. |
| [`tests/vision/preprocess_test.cpp:L14`](../../../../OSS/basalt/tests/vision/preprocess_test.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/preprocess_test.cpp#L14) | Regression test/support source with entry points `main` (L14), `Case` (L16). Pair its setup/assertions with the production path. |
| [`tests/vision/video_test.cpp:L25`](../../../../OSS/basalt/tests/vision/video_test.cpp#L25) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/vision/video_test.cpp#L25) | Regression test/support source with entry points `check` (L25), `join` (L31), `rules` (L38), `Fit` (L51). Pair its setup/assertions with the production path. |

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

**Coverage ledger:** 11 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
