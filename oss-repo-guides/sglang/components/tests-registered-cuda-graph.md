# Registered tests: cuda graph

**Scope:** test/registered/cuda_graph · **Tracked files:** 8 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/cuda_graph/breakable/test_bcg_with_lora.py :L13-L18](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_bcg_with_lora.py#L13-L18) | .py | doc: Nightly csgmv breakable-prefill checks; the legacy Triton arm is defines: TestBCGLoRACsgmv |
| [test/registered/cuda_graph/breakable/test_bcg_with_lora_triton.py :L13-L18](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_bcg_with_lora_triton.py#L13-L18) | .py | doc: Nightly legacy Triton breakable-prefill checks; the csgmv arm is defines: TestBCGLoRATriton |
| [test/registered/cuda_graph/breakable/test_bcg_with_speculative_decoding.py :L18-L42](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_bcg_with_speculative_decoding.py#L18-L42) | .py | doc: Test breakable CUDA graph (BCG) coexisting with EAGLE3 speculative defines: TestBCGWithEAGLE3 |
| [test/registered/cuda_graph/breakable/test_bcg_with_speculative_decoding_extra.py :L14-L38](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_bcg_with_speculative_decoding_extra.py#L14-L38) | .py | doc: Extra: BCG coexistence with MTP (NEXTN) speculative decoding. defines: TestBCGWithMTP |
| [test/registered/cuda_graph/breakable/test_breakable_cuda_graph.py :L34-L58](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_breakable_cuda_graph.py#L34-L58) | .py | defines: TestBreakableCUDAGraphBasic, TestBreakGraphHelper, TestBreakableCudaGraph |
| [test/registered/cuda_graph/breakable/test_deepseek_dual_stream_outputs.py :L19-L43](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_deepseek_dual_stream_outputs.py#L19-L43) | .py | doc: CUDA dispatch, fake shapes and replay for the uncompleted dual-stream outputs. defines: DualStreamOperand, TestDualStreamOutputs |
| [test/registered/cuda_graph/breakable/test_empty_view_capture.py :L22-L46](../../../../OSS/sglang/test/registered/cuda_graph/breakable/test_empty_view_capture.py#L22-L46) | .py | doc: Empty eager-break arguments must not pin their nonempty projection bases. defines: TestEmptyViewCapture |
| [test/registered/cuda_graph/full_prefill/test_full_cuda_graph_prefill.py :L39-L63](../../../../OSS/sglang/test/registered/cuda_graph/full_prefill/test_full_cuda_graph_prefill.py#L39-L63) | .py | doc: Integration tests for the full prefill CUDA graph backend. defines: _prefill_graph_count, TestFullCudaGraphPrefill, TestFullCudaGraphPipelineParallel, TestFullCudaGraphPrefillWithEagle… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
