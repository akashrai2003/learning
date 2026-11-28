# Registered tests: unit/kernels

**Scope:** test/registered/unit/kernels · **Tracked files:** 9 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/kernels/test_arch_gates.py :L22-L46](../../../../OSS/sglang/test/registered/unit/kernels/test_arch_gates.py#L22-L46) | .py | doc: Architecture gates of kernel entry points, on faked architectures (no GPU). defines: _cuda_arch, _hip_arch, fake_arch, test_hpc_bf16xfp32_gemm_needs_nvidia_sm9x, _swa_launch_config, te… |
| [test/registered/unit/kernels/test_device_guard.py :L17-L38](../../../../OSS/sglang/test/registered/unit/kernels/test_device_guard.py#L17-L38) | .py | doc: ``device_guard`` enters a tensor's CUDA device only when it is not the current one. defines: test_current_device_enters_no_guard, test_other_device_is_entered_and_restored |
| [test/registered/unit/kernels/test_dspark_npu_output_contract.py :L15-L39](../../../../OSS/sglang/test/registered/unit/kernels/test_dspark_npu_output_contract.py#L15-L39) | .py | defines: TestNpuBuildOutTokens |
| [test/registered/unit/kernels/test_fused_op.py :L22-L46](../../../../OSS/sglang/test/registered/unit/kernels/test_fused_op.py#L22-L46) | .py | doc: GPU-free BaseFusedOp + registry / spec unit tests (RFC #29630). defines: _ToyAdd, _CudaOnlyToy, _reset_global_state, _t, test_available_backends, test_capability_gates_eligibility, tes… |
| [test/registered/unit/kernels/test_fused_op_dispatch.py :L39-L63](../../../../OSS/sglang/test/registered/unit/kernels/test_fused_op_dispatch.py#L39-L63) | .py | doc: Dispatch-contract tests for the unified ``BaseFusedOp`` (RFC #29630, #26426). defines: _reset_global_state, _mock_platform, _compiler_state, _OotTensorOp, _KeepOotDispatch, forward_myp… |
| [test/registered/unit/kernels/test_gdn_chunk_output_dispatch.py :L14-L38](../../../../OSS/sglang/test/registered/unit/kernels/test_gdn_chunk_output_dispatch.py#L14-L38) | .py | defines: TestGDNChunkOutputDispatch |
| [test/registered/unit/kernels/test_jit_cache.py :L30-L54](../../../../OSS/sglang/test/registered/unit/kernels/test_jit_cache.py#L30-L54) | .py | doc: CPU-only tests for the JIT build pipeline: ninja generation and the cache. defines: _stub_tvm_ffi_paths, _fresh_digests, _write, _spec, _build_key, _entries, _publish_leaf, test_in_tre… |
| [test/registered/unit/kernels/test_kernels_namespace.py :L30-L54](../../../../OSS/sglang/test/registered/unit/kernels/test_kernels_namespace.py#L30-L54) | .py | doc: GPU-free import / registry / selector tests for ``sglang.kernels`` (RFC #29630). defines: test_single_backend_resolves_without_backend, test_bf16_linear_backends_share_one_contract, te… |
| [test/registered/unit/kernels/test_unlimited_ocr_dash_dispatch.py :L35-L59](../../../../OSS/sglang/test/registered/unit/kernels/test_unlimited_ocr_dash_dispatch.py#L35-L59) | .py | doc: The DASH dispatch wrappers keep the signatures of the Triton entry points they replace. defines: _parameters, TestDashDispatchSignatures |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
