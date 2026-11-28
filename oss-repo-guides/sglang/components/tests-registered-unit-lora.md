# Registered tests: unit/lora

**Scope:** test/registered/unit/lora · **Tracked files:** 29 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 29 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/lora/test_dense_prefill_graph_replay.py :L21-L45](../../../../OSS/sglang/test/registered/unit/lora/test_dense_prefill_graph_replay.py#L21-L45) | .py | doc: Dense legacy-Triton LoRA prefill CUDA-graph replay with ragged adapters. defines: TestDenseLoRAPrefillGraph |
| [test/registered/unit/lora/test_eviction_policy.py :L26-L38](../../../../OSS/sglang/test/registered/unit/lora/test_eviction_policy.py#L26-L38) | .py | doc: The eviction policy must honour the candidate set it is given. defines: TestLoRAEvictionPolicy |
| [test/registered/unit/lora/test_experimental_sgl_marlin_multi_prefill.py :L22-L46](../../../../OSS/sglang/test/registered/unit/lora/test_experimental_sgl_marlin_multi_prefill.py#L22-L46) | .py | doc: CUDA parity for the multi-slot shared-outer Marlin prefill factorization: the defines: _set_mapping, _reference_gate, _reference_down, _run_factored_pipeline, test_multi_shared_outer_p… |
| [test/registered/unit/lora/test_experimental_sgl_marlin_policy.py :L25-L49](../../../../OSS/sglang/test/registered/unit/lora/test_experimental_sgl_marlin_policy.py#L25-L49) | .py | doc: Guards the LoRA + non-trivial expert-placement startup rejection; reds when a defines: _validate_server, test_lora_ep_placement_validation |
| [test/registered/unit/lora/test_experimental_sgl_marlin_runtime_unit.py :L36-L60](../../../../OSS/sglang/test/registered/unit/lora/test_experimental_sgl_marlin_runtime_unit.py#L36-L60) | .py | doc: CPU-only runtime-flow tests for the experimental Marlin MoE-LoRA runner: defines: _module_source_path, _module_level_bindings, test_cuda_only_kernel_imports_resolve, _stub_module, _Com… |
| [test/registered/unit/lora/test_experimental_sgl_marlin_shared_outer_reduce.py :L29-L53](../../../../OSS/sglang/test/registered/unit/lora/test_experimental_sgl_marlin_shared_outer_reduce.py#L29-L53) | .py | doc: Guards the fused shared-outer Marlin decode reduction against the three-launch defines: test_gate_delta_activation_matches_two_projection_reference, test_private_delta_projection_write… |
| [test/registered/unit/lora/test_inkling_linearized_lora_unit.py :L40-L64](../../../../OSS/sglang/test/registered/unit/lora/test_inkling_linearized_lora_unit.py#L40-L64) | .py | doc: Inkling legacy/V2 sink operand layouts, in-place adapter refresh, and TP sharding. defines: _FakeSharedSink, _load_sink_lora_module, _new_sink, _adapter, _hf_config, _inkling_config, _… |
| [test/registered/unit/lora/test_lm_head_pruning.py :L31-L55](../../../../OSS/sglang/test/registered/unit/lora/test_lm_head_pruning.py#L31-L55) | .py | doc: Keep LoRA lm_head segmentation aligned with logits-state pruning. defines: TestLMHeadPruning |
| [test/registered/unit/lora/test_lora_drainer.py :L23-L47](../../../../OSS/sglang/test/registered/unit/lora/test_lora_drainer.py#L23-L47) | .py | doc: CPU-only tests for LoRA draining and adapter-slot admission. defines: make_req, starving_req, TestLoRADrainer |
| [test/registered/unit/lora/test_lora_forward_with_base.py :L18-L42](../../../../OSS/sglang/test/registered/unit/lora/test_lora_forward_with_base.py#L18-L42) | .py | doc: CPU contracts for LoRA MoE batch metadata and manager graph-mode plumbing. defines: _lora_method, test_moe_core_calls_bound_runner_with_batch_metadata, test_manager_preserves_graph_fla… |
| [test/registered/unit/lora/test_lora_inactive_batch_skip.py :L23-L47](../../../../OSS/sglang/test/registered/unit/lora/test_lora_inactive_batch_skip.py#L23-L47) | .py | doc: Skip dense LoRA for adapter-free batches, except when capturing adapter graphs. defines: _Layer, _Backend, _layer, _attn, capture, test_outside_capture_only_an_inactive_v2_batch_skips_… |
| [test/registered/unit/lora/test_lora_manager_init_modules.py :L49-L73](../../../../OSS/sglang/test/registered/unit/lora/test_lora_manager_init_modules.py#L49-L73) | .py | doc: LoRA attachment and target-validation contracts. defines: _TiedEmbedding, _ParallelLMHead, TestTiedLMHeadLoRA, TestShouldApplyLoRAGate, TestModelLoRAScope, _MockLinearBase, _MockFusedM… |
| [test/registered/unit/lora/test_lora_moe_inplace_unit.py :L22-L46](../../../../OSS/sglang/test/registered/unit/lora/test_lora_moe_inplace_unit.py#L22-L46) | .py | doc: LoRA MoE must not overwrite inputs shared experts read on another stream. defines: _make_base_layer, FusedMoEWithLoRAInplaceTest |
| [test/registered/unit/lora/test_lora_overlap_loader_unit.py :L41-L65](../../../../OSS/sglang/test/registered/unit/lora/test_lora_overlap_loader_unit.py#L41-L65) | .py | doc: LoRAOverlapLoader bookkeeping with the device module mocked out. A stale defines: TestLoRAOverlapLoader |
| [test/registered/unit/lora/test_lora_pp.py :L51-L75](../../../../OSS/sglang/test/registered/unit/lora/test_lora_pp.py#L51-L75) | .py | defines: _req, _batch, _lora_manager, TestAllPPLoras, TestFetchKeepsLiveAdapters, _stage_pool, _allocated, _o_proj_weight … |
| [test/registered/unit/lora/test_lora_spec_verify_batch_info.py :L31-L55](../../../../OSS/sglang/test/registered/unit/lora/test_lora_spec_verify_batch_info.py#L31-L55) | .py | doc: Unit tests for LoRA batch-info preparation under TARGET_VERIFY. defines: _verify_batch, TestLoRASpecVerifyBatchInfo |
| [test/registered/unit/lora/test_lora_startup_contracts.py :L31-L55](../../../../OSS/sglang/test/registered/unit/lora/test_lora_startup_contracts.py#L31-L55) | .py | doc: Startup-time LoRA contracts kept at weekly cadence. defines: TestEvictionPolicyOrder, TestStartupValidation, TestLagunaPerLayerAttentionDims, TestBeamLoraConstruction |
| [test/registered/unit/lora/test_mem_pool_ep_unit.py :L33-L57](../../../../OSS/sglang/test/registered/unit/lora/test_mem_pool_ep_unit.py#L33-L57) | .py | doc: Unit tests for LoRAMemoryPool's MoE expert-parallel (EP) handling. defines: _FakeBaseLayerWithLoRA, _FakeFusedMoEWithLoRA, _IdentityMoeSlices, _FakeSharedMoeLayer, _FakeRoutedMoeLayer,… |
| [test/registered/unit/lora/test_mem_pool_layouts.py :L28-L52](../../../../OSS/sglang/test/registered/unit/lora/test_mem_pool_layouts.py#L28-L52) | .py | doc: Weekly layout contract for LoRAMemoryPool buffer shapes. defines: _FakeBaseLayerWithLoRA, _FakeFusedMoEWithLoRA, _make_pool, _shapes, _HiddenDimModel, _FakeRowLinear, _FakeColLinear, _… |
| [test/registered/unit/lora/test_moe_lora_contiguous_bounds.py :L14-L38](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_contiguous_bounds.py#L14-L38) | .py | doc: Pure-math bounds of the contiguous row domain: the padded-row ceiling and defines: TestAlignedSegmentMath, TestCuteDslContiguousScheduleGeometry |
| [test/registered/unit/lora/test_moe_lora_gemm_config_store.py :L38-L62](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_gemm_config_store.py#L38-L62) | .py | doc: Tuned GEMM tables load from the env override dir, fall back per file to the defines: _write, _load, test_valid_table_loads_via_env_override, test_an_override_dir_without_the_file_inher… |
| [test/registered/unit/lora/test_moe_lora_info.py :L34-L58](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_info.py#L34-L58) | .py | doc: MoE LoRA batch metadata: token-to-adapter mapping and CUDA-graph buffers. defines: _expected_adapter_enabled, test_compute_moe_lora_info_expands_segments, test_compute_moe_lora_info_cp… |
| [test/registered/unit/lora/test_moe_lora_masked_capacity.py :L16-L27](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_masked_capacity.py#L16-L27) | .py | doc: Masked capacity is the smallest positive aligned bound; anything smaller defines: test_masked_capacity_is_minimal_positive_alignment |
| [test/registered/unit/lora/test_moe_lora_plan_tables.py :L18-L42](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_plan_tables.py#L18-L42) | .py | doc: Invalid plan-table rows fail at load, even rows the selector never picks. defines: _packaged_plans, override_table, _resolve, test_invalid_unselected_rows_fail_at_load |
| [test/registered/unit/lora/test_moe_lora_prefill_graph_contract.py :L30-L54](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_prefill_graph_contract.py#L30-L54) | .py | doc: CPU contracts for graph metadata and scratch using exact production method bodies. defines: _load_class_with_members, _load_function, grouped_a_runner, test_grouped_a_splitk_scratch_an… |
| [test/registered/unit/lora/test_moe_lora_provider_contract.py :L19-L43](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_provider_contract.py#L19-L43) | .py | doc: Real provider methods test admission, geometry, and finalization with GPU boundaries mocked. defines: TestNvFp4PreparedQuantInfo, TestProviderGeometry, TestMaterializedFinalize, TestRu… |
| [test/registered/unit/lora/test_moe_lora_route_factory.py :L21-L45](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_route_factory.py#L21-L45) | .py | doc: CPU routing/workspace contracts; CUDA tests check route contents and replay. defines: _load, test_large_route_scratch_is_fresh_or_workspace_backed, test_stream_keys_separate_scratch_an… |
| [test/registered/unit/lora/test_moe_lora_stage_dispatch.py :L24-L48](../../../../OSS/sglang/test/registered/unit/lora/test_moe_lora_stage_dispatch.py#L24-L48) | .py | doc: The token-dense LoRA-A family reaches its executor and writes its bridge. defines: _method, test_a_family_writes_its_bridge |
| [test/registered/unit/lora/test_triton_dp_attention_unit.py :L43-L67](../../../../OSS/sglang/test/registered/unit/lora/test_triton_dp_attention_unit.py#L43-L67) | .py | doc: CPU-only LoRA routing contracts: DP-attention layouts and the all-base fast path. defines: global_lm_head, _batch_info, _routes, _LocalOnlyLoRABackend, TestDPAttentionBackendContract, … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
