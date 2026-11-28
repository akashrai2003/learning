# Registered tests: unit/layers/moe

**Scope:** test/registered/unit/layers/moe · **Tracked files:** 32 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 32 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/layers/moe/paged_experts/test_expert_cache.py :L59-L83](../../../../OSS/sglang/test/registered/unit/layers/moe/paged_experts/test_expert_cache.py#L59-L83) | .py | doc: The expert cache (``--paged-experts-enable-disk``): unit tests on CPU, with temporary defines: _load_through_loader, _cached_post_load, _every_second, _rows_then_page_out_kept, _CacheC… |
| [test/registered/unit/layers/moe/paged_experts/test_paged_experts.py :L77-L101](../../../../OSS/sglang/test/registered/unit/layers/moe/paged_experts/test_paged_experts.py#L77-L101) | .py | defines: _captured, _LinearMoE, _CpuStore, _CpuTiered, _sum_top_k, _CompactingContract, _SkippingContract, _reference … |
| [test/registered/unit/layers/moe/test_aiter_megamoe_rank_sync.py :L14-L38](../../../../OSS/sglang/test/registered/unit/layers/moe/test_aiter_megamoe_rank_sync.py#L14-L38) | .py | defines: test_mlp_sync_retains_full_vector_without_tp_gather |
| [test/registered/unit/layers/moe/test_aiter_runner.py :L22-L46](../../../../OSS/sglang/test/registered/unit/layers/moe/test_aiter_runner.py#L22-L46) | .py | defines: _runner_input, _quant_info, _install_fake_aiter, test_aiter_runner_forwards_no_combine_and_extra_fused_moe_kwargs, test_aiter_runner_rejects_no_combine_when_fused_moe_does_not_supp… |
| [test/registered/unit/layers/moe/test_deepep_import_guard.py :L63-L87](../../../../OSS/sglang/test/registered/unit/layers/moe/test_deepep_import_guard.py#L63-L87) | .py | doc: CPU regression: a failing ``deep_ep`` import must not break other servers. defines: TestDeepEPImportGuard |
| [test/registered/unit/layers/moe/test_deepep_v2_buffer_lifecycle.py :L17-L41](../../../../OSS/sglang/test/registered/unit/layers/moe/test_deepep_v2_buffer_lifecycle.py#L17-L41) | .py | doc: CPU-only tests for the DeepEP v2 ElasticBuffer ownership facade. defines: _FakeGroup, _FakeBuffer, TestDeepEPv2BufferLifecycle |
| [test/registered/unit/layers/moe/test_deepep_v2_masked_slab.py :L20-L44](../../../../OSS/sglang/test/registered/unit/layers/moe/test_deepep_v2_masked_slab.py#L20-L44) | .py | doc: Tests for the DeepEP v2 expanded/masked repack kernels. defines: _build_layout, _real_rows, TestDeepEPv2MaskedSlab, TestDeepEPv2HandleLifecycle |
| [test/registered/unit/layers/moe/test_deepep_v2_wire_dtype.py :L29-L53](../../../../OSS/sglang/test/registered/unit/layers/moe/test_deepep_v2_wire_dtype.py#L29-L53) | .py | doc: CPU-only tests for the DeepEP v2 BF16 / FP8 wire format. defines: _FakeGroup, _FakeHandle, _FakeBuffer, _fake_quant, _DeepEPv2WireDtypeBase, TestDeepEPv2WireDtype, TestDeepEPv2Dispatch… |
| [test/registered/unit/layers/moe/test_ep_dispatcher_construction.py :L13-L37](../../../../OSS/sglang/test/registered/unit/layers/moe/test_ep_dispatcher_construction.py#L13-L37) | .py | doc: CPU tests for the construction of the EP token dispatchers. defines: _RecordingImpl, TestNixlDispatcherBaseState |
| [test/registered/unit/layers/moe/test_flashinfer_a2a_wide_ep.py :L21-L45](../../../../OSS/sglang/test/registered/unit/layers/moe/test_flashinfer_a2a_wide_ep.py#L21-L45) | .py | defines: TestFlashinferA2AWideEPPlumbing |
| [test/registered/unit/layers/moe/test_flashinfer_cutlass_swiglu_params.py :L37-L61](../../../../OSS/sglang/test/registered/unit/layers/moe/test_flashinfer_cutlass_swiglu_params.py#L37-L61) | .py | doc: Unit tests for FlashInfer CUTLASS MoE runner helpers. defines: _SingleRankMoeLayer, TestMaterializeSwigluParamsForCutlass, _dispatch_output, _run_bf16_cutlass, _run_mxfp4_w4a16_cutlass… |
| [test/registered/unit/layers/moe/test_flashinfer_dispatcher.py :L24-L48](../../../../OSS/sglang/test/registered/unit/layers/moe/test_flashinfer_dispatcher.py#L24-L48) | .py | defines: _RecordingCommunication, _make_dispatcher, _dispatch_without_dp, TestFlashinferDispatcher, TestFlashinferRunnerDispatchFormats |
| [test/registered/unit/layers/moe/test_flashinfer_megamoe.py :L15-L39](../../../../OSS/sglang/test/registered/unit/layers/moe/test_flashinfer_megamoe.py#L15-L39) | .py | defines: _load_megamoe_module, _load_autotune_module, _profile_fixture, test_megamoe_startup_profiles_are_prepared_once, test_megamoe_profile_selection_uses_all_dp_ranks, test_megamoe_witho… |
| [test/registered/unit/layers/moe/test_fused_moe_native.py :L13-L37](../../../../OSS/sglang/test/registered/unit/layers/moe/test_fused_moe_native.py#L13-L37) | .py | defines: TestFusedMoeNative |
| [test/registered/unit/layers/moe/test_fused_shared_expert_scaling.py :L27-L51](../../../../OSS/sglang/test/registered/unit/layers/moe/test_fused_shared_expert_scaling.py#L27-L51) | .py | doc: Routed and shared contributions must each receive their scale exactly once. defines: TestFusedSharedExpertScaling |
| [test/registered/unit/layers/moe/test_hpc_ops_runner_guard.py :L18-L42](../../../../OSS/sglang/test/registered/unit/layers/moe/test_hpc_ops_runner_guard.py#L18-L42) | .py | doc: Startup guards for MoE runner and dispatcher quantization contracts. defines: _moe_flags, test_non_hpc_runner_rejected_when_hpc_ops_requested, test_triton_runner_allowed_without_hpc_op… |
| [test/registered/unit/layers/moe/test_humming_runner.py :L24-L48](../../../../OSS/sglang/test/registered/unit/layers/moe/test_humming_runner.py#L24-L48) | .py | doc: CPU coverage for Humming routing metadata, scale plumbing, and workspace reuse. defines: runner_module, make_runner, test_indexed_alignment_matches_each_gemm, test_input_scale_levels_a… |
| [test/registered/unit/layers/moe/test_humming_runner_gpu.py :L19-L43](../../../../OSS/sglang/test/registered/unit/layers/moe/test_humming_runner_gpu.py#L19-L43) | .py | doc: GPU numerical regressions for the Humming two-GEMM MoE runner. defines: TestHummingRunnerGPU |
| [test/registered/unit/layers/moe/test_mega_moe_decode_capacity.py :L30-L54](../../../../OSS/sglang/test/registered/unit/layers/moe/test_mega_moe_decode_capacity.py#L30-L54) | .py | doc: MegaMoE capacity selection must keep one cross-rank wire protocol. defines: _layer, runtime, _built, _forwarded, _run_step, test_rank_local_rows_across_the_decode_capacity_fail_instead… |
| [test/registered/unit/layers/moe/test_mega_moe_deepgemm_api.py :L40-L64](../../../../OSS/sglang/test/registered/unit/layers/moe/test_mega_moe_deepgemm_api.py#L40-L64) | .py | doc: Unit tests for the DeepGEMM MegaMoE interface. defines: TestDeepGemmMegaMoeApi |
| [test/registered/unit/layers/moe/test_moe_expert_executor.py :L21-L45](../../../../OSS/sglang/test/registered/unit/layers/moe/test_moe_expert_executor.py#L21-L45) | .py | doc: CPU-only tests for out-of-tree MoE expert executor selection. defines: _context, _FakeExecutor, _FakeTopK, _OutOfTreePlatformWithoutExecutor, _StandardA2ABackend, _DeepEPA2ABackend, Te… |
| [test/registered/unit/layers/moe/test_moe_runner_config_placement.py :L25-L49](../../../../OSS/sglang/test/registered/unit/layers/moe/test_moe_runner_config_placement.py#L25-L49) | .py | doc: A MoE layer owns its placement, and the fused funcs read it through the defines: _layer, _placement, test_a_config_without_a_layer_has_no_placement, test_the_config_reads_the_layer_pla… |
| [test/registered/unit/layers/moe/test_moe_runner_extensions.py :L38-L62](../../../../OSS/sglang/test/registered/unit/layers/moe/test_moe_runner_extensions.py#L38-L62) | .py | defines: _TestDispatchRunnerCore, isolated_runner_registries, test_registered_runner_core_uses_standard_dispatch, test_runner_core_registration_can_override_builtin_backend, test_runner_bac… |
| [test/registered/unit/layers/moe/test_moe_utils.py :L32-L56](../../../../OSS/sglang/test/registered/unit/layers/moe/test_moe_utils.py#L32-L56) | .py | doc: -1 drop-sentinel handling at the sgl-kernel-xpu fused_experts call sites. defines: TestRouteDroppedExpertsToLocal, TestXpuCallSitesNeverPassTheSentinel |
| [test/registered/unit/layers/moe/test_pplx_dispatcher_quantize.py :L16-L40](../../../../OSS/sglang/test/registered/unit/layers/moe/test_pplx_dispatcher_quantize.py#L16-L40) | .py | doc: GPU test for the pplx dispatcher's FP8 wire quantization. defines: TestPplxFp8Quantize |
| [test/registered/unit/layers/moe/test_standard_dispatcher.py :L36-L60](../../../../OSS/sglang/test/registered/unit/layers/moe/test_standard_dispatcher.py#L36-L60) | .py | defines: _ep_dispatcher, _LazyDispatcher, TestStandardDispatcherPrebuild, TestLayerRunnerDispatch |
| [test/registered/unit/layers/moe/test_standard_dispatcher_runner_backend.py :L35-L59](../../../../OSS/sglang/test/registered/unit/layers/moe/test_standard_dispatcher_runner_backend.py#L35-L59) | .py | doc: StandardDispatcher must give local expert ids to a runner that needs them. defines: ep2_rank0, cutlass_pin, _config, _dispatch_ids, test_direct_local_backend_is_independent_of_request,… |
| [test/registered/unit/layers/moe/test_topk_batch_invariant_eager.py :L27-L51](../../../../OSS/sglang/test/registered/unit/layers/moe/test_topk_batch_invariant_eager.py#L27-L51) | .py | doc: In batch-invariant mode the torch.compile'd MoE routing functions run eagerly. defines: _compiled_must_not_run, TestTopkBatchInvariantEager |
| [test/registered/unit/layers/moe/test_topk_correction_bias_cache.py :L16-L40](../../../../OSS/sglang/test/registered/unit/layers/moe/test_topk_correction_bias_cache.py#L16-L40) | .py | defines: _routing_inputs, CorrectionBiasCacheTestMixin, TestCorrectionBiasCacheCPU |
| [test/registered/unit/layers/moe/test_topk_routing_inputs.py :L62-L86](../../../../OSS/sglang/test/registered/unit/layers/moe/test_topk_routing_inputs.py#L62-L86) | .py | doc: Routing follows the owning layer and active batch across target/draft and TBO. defines: _batch, _placement, TestTopKRoutingInputs |
| [test/registered/unit/layers/moe/test_w4afp8_deepep_dtype.py :L23-L47](../../../../OSS/sglang/test/registered/unit/layers/moe/test_w4afp8_deepep_dtype.py#L23-L47) | .py | doc: CPU regressions for W4AFP8 DeepEP dispatcher dtypes. defines: TestW4AFP8DeepEPDispatcherDtype |
| [test/registered/unit/layers/moe/test_w4afp8_deepep_post_reorder.py :L30-L54](../../../../OSS/sglang/test/registered/unit/layers/moe/test_w4afp8_deepep_post_reorder.py#L30-L54) | .py | doc: Regression test for W4AFP8 DeepEP-normal post-reorder scaling. defines: _KernelLauncher, TestW4AFP8DeepEPNormalPostReorder |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
