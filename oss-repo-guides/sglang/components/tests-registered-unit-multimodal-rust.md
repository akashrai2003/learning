# Registered tests: unit/multimodal/rust

**Scope:** test/registered/unit/multimodal/rust · **Tracked files:** 14 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/multimodal/rust/_mm_rust_utils.py :L23-L47](../../../../OSS/sglang/test/registered/unit/multimodal/rust/_mm_rust_utils.py#L23-L47) | .py | doc: Shared fixtures for the Rust multimodal suites. defines: load_core, make_image, image_bytes, spec_json |
| [test/registered/unit/multimodal/rust/inkling/test_bindings.py :L32-L56](../../../../OSS/sglang/test/registered/unit/multimodal/rust/inkling/test_bindings.py#L32-L56) | .py | doc: Smoke coverage for the ``_core.inkling`` PyO3 bindings. defines: TestInklingBindings |
| [test/registered/unit/multimodal/rust/qwen/_fixtures.py :L31-L55](../../../../OSS/sglang/test/registered/unit/multimodal/rust/qwen/_fixtures.py#L31-L55) | .py | defines: make_processor, snapshot |
| [test/registered/unit/multimodal/rust/qwen/test_driver.py :L43-L67](../../../../OSS/sglang/test/registered/unit/multimodal/rust/qwen/test_driver.py#L43-L67) | .py | doc: Native driver error paths: out-of-scope and malformed inputs are rejected. defines: gif_bytes, TestNativeDriverErrorPaths |
| [test/registered/unit/multimodal/rust/qwen/test_e2e_parity.py :L46-L70](../../../../OSS/sglang/test/registered/unit/multimodal/rust/qwen/test_e2e_parity.py#L46-L70) | .py | doc: End-to-end parity at the scheduler-input boundary. defines: TestQwenE2eParity, TestQwenE2eParityPil |
| [test/registered/unit/multimodal/rust/qwen/test_preprocess.py :L44-L68](../../../../OSS/sglang/test/registered/unit/multimodal/rust/qwen/test_preprocess.py#L44-L68) | .py | doc: Qwen native image preprocessing parity against Transformers. defines: TestQwenImagePreprocess |
| [test/registered/unit/multimodal/rust/qwen/test_rust_mm_processor.py :L39-L63](../../../../OSS/sglang/test/registered/unit/multimodal/rust/qwen/test_rust_mm_processor.py#L39-L63) | .py | doc: The mm-item hash contract of the native Qwen path. defines: raw_bytes, TestQwenRustMmHashes |
| [test/registered/unit/multimodal/rust/qwen/test_token_layout_mrope.py :L42-L66](../../../../OSS/sglang/test/registered/unit/multimodal/rust/qwen/test_token_layout_mrope.py#L42-L66) | .py | doc: Qwen placeholder expansion, offsets, and M-RoPE parity. defines: TestQwenPromptGeometry |
| [test/registered/unit/multimodal/rust/shared/test_fetch.py :L34-L58](../../../../OSS/sglang/test/registered/unit/multimodal/rust/shared/test_fetch.py#L34-L58) | .py | doc: Model-independent parity tests for Rust multimodal source loading. defines: TestRustMediaSourceLoading |
| [test/registered/unit/multimodal/rust/shared/test_image_decode.py :L28-L52](../../../../OSS/sglang/test/registered/unit/multimodal/rust/shared/test_image_decode.py#L28-L52) | .py | doc: Model-independent image decode parity for Rust MM. defines: encode, TestRustImageDecode |
| [test/registered/unit/multimodal/rust/shared/test_partition_cores.py :L23-L47](../../../../OSS/sglang/test/registered/unit/multimodal/rust/shared/test_partition_cores.py#L23-L47) | .py | doc: ``rust_server.config._partition_cores``: the pool cores must defines: partition, listener_pools, TestPartitionCores, TestFrontendCpuShare |
| [test/registered/unit/multimodal/rust/shared/test_rust_mm_gate.py :L30-L54](../../../../OSS/sglang/test/registered/unit/multimodal/rust/shared/test_rust_mm_gate.py#L30-L54) | .py | doc: The Rust-MM launch gate's family selection. defines: processor_cls_for, TestRustMmGate |
| [test/registered/unit/multimodal/rust/shared/test_rust_server_extension.py :L59-L83](../../../../OSS/sglang/test/registered/unit/multimodal/rust/shared/test_rust_server_extension.py#L59-L83) | .py | doc: Model packages use one extension for server arguments and worker startup. defines: _StreamedReq, build_rust_frame_metadata_fixture, generation_payload, build_rust_customized_info_fixtu… |
| [test/registered/unit/multimodal/rust/shared/test_wrap_encoded.py :L32-L56](../../../../OSS/sglang/test/registered/unit/multimodal/rust/shared/test_wrap_encoded.py#L32-L56) | .py | doc: ``RustMmProcessor.wrap_encoded``: the drain-time defines: TestWrapEncoded, FakeShmBuffer, segment_exists, TestWrapEncodedShm, TestDrainShmOwnership |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
