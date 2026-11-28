# Registered tests: unit/eplb

**Scope:** test/registered/unit/eplb · **Tracked files:** 10 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/eplb/test_append_trivial_expert_slots.py :L21-L44](../../../../OSS/sglang/test/registered/unit/eplb/test_append_trivial_expert_slots.py#L21-L44) | .py | doc: Unit tests for append_trivial_expert_slots — no server, no model loading. defines: TestAppendTrivialExpertSlots |
| [test/registered/unit/eplb/test_balanced_packing.py :L15-L39](../../../../OSS/sglang/test/registered/unit/eplb/test_balanced_packing.py#L15-L39) | .py | doc: Unit tests for balanced_packing — no server, no model loading. defines: TestBalancedPacking, _reference_balanced_packing |
| [test/registered/unit/eplb/test_compute_logical_to_rank_dispatch_physical_map.py :L23-L47](../../../../OSS/sglang/test/registered/unit/eplb/test_compute_logical_to_rank_dispatch_physical_map.py#L23-L47) | .py | doc: Unit tests for compute_logical_to_rank_dispatch_physical_map — no server, no model loading. defines: _published, _make_logical_to_all_physical_map, TestComputeLogicalToRankDispatchPhys… |
| [test/registered/unit/eplb/test_dispatch_dtype_preservation.py :L29-L53](../../../../OSS/sglang/test/registered/unit/eplb/test_dispatch_dtype_preservation.py#L29-L53) | .py | doc: Unit tests for dtype preservation in topk_ids_logical_to_physical dispatch. defines: _make_identity_info, _make_permuted_info, TestStaticDispatchDtype, TestDynamicDispatchDtype |
| [test/registered/unit/eplb/test_expert_distribution_disabled_pass.py :L28-L52](../../../../OSS/sglang/test/registered/unit/eplb/test_expert_distribution_disabled_pass.py#L28-L52) | .py | doc: Draft forwards must not occupy the target expert-distribution window (#48603). defines: _batch, _model_runner_path, _model_runner_forward_node, TestRecorderWithoutExpertLocation, TestD… |
| [test/registered/unit/eplb/test_expert_location_weight_loading.py :L34-L58](../../../../OSS/sglang/test/registered/unit/eplb/test_expert_location_weight_loading.py#L34-L58) | .py | doc: Which physical slots the MoE weight loaders fill; no server, no model loading. defines: _metadata, _random_layout, _stand_in_layer, _published, _load_with_fused_moe, _scale_up_layout, … |
| [test/registered/unit/eplb/test_megamoe_prefill_recorder.py :L23-L47](../../../../OSS/sglang/test/registered/unit/eplb/test_megamoe_prefill_recorder.py#L23-L47) | .py | defines: _batch, TestMegaMoEPrefillRecorder, TestInfiniteBuffer |
| [test/registered/unit/eplb/test_npu_weight_storage.py :L20-L44](../../../../OSS/sglang/test/registered/unit/eplb/test_npu_weight_storage.py#L20-L44) | .py | doc: Regress EPLB rejecting packed NZ views or corrupting shared expert slots. defines: TestNpuExpertWeightStorage |
| [test/registered/unit/eplb/test_unsourced_expert_slots.py :L18-L42](../../../../OSS/sglang/test/registered/unit/eplb/test_unsourced_expert_slots.py#L18-L42) | .py | doc: A p2p recv from a retired rank must not publish its unfilled buffer. defines: TestUnsourcedSlotsAreNotPublished |
| [test/registered/unit/eplb/test_waterfill_eplb.py :L24-L48](../../../../OSS/sglang/test/registered/unit/eplb/test_waterfill_eplb.py#L24-L48) | .py | doc: Unit tests for Waterfill and EPLB updater compatibility. defines: _FakeExpertParam, TestWaterfillEPLB |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
