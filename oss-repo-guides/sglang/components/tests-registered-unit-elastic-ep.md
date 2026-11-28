# Registered tests: unit/elastic ep

**Scope:** test/registered/unit/elastic_ep · **Tracked files:** 18 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/elastic_ep/_fakes.py :L10-L34](../../../../OSS/sglang/test/registered/unit/elastic_ep/_fakes.py#L10-L34) | .py | doc: Shared fakes for the elastic EP scale-down unit tests. defines: RecordingDriver |
| [test/registered/unit/elastic_ep/test_adopt_scaled_mega_gate.py :L18-L42](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_adopt_scaled_mega_gate.py#L18-L42) | .py | doc: A scale adopts its layout in place, and MegaGate's cached int32 maps must follow: defines: _metadata, TestAdoptScaledMegaGate |
| [test/registered/unit/elastic_ep/test_departure_gate.py :L24-L48](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_departure_gate.py#L24-L48) | .py | doc: Only the mlp_sync gather clears DRAIN: a timer exit would gate a survivor's batch defines: TestDepartureGate |
| [test/registered/unit/elastic_ep/test_drain_idle_predicate.py :L21-L45](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_drain_idle_predicate.py#L21-L45) | .py | doc: What a draining retiree counts as its own work, and the shrink gate's scope. defines: _gate, TestPendingResults, TestShrinkGateScope, TestRejectedStageReleasesDrainingSlots |
| [test/registered/unit/elastic_ep/test_elastic_stage_plan.py :L15-L29](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_elastic_stage_plan.py#L15-L29) | .py | doc: Unit tests for the elastic staged-grow planner — no server, no model loading. defines: TestElasticStagePlan |
| [test/registered/unit/elastic_ep/test_expert_map_repair.py :L18-L42](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_expert_map_repair.py#L18-L42) | .py | doc: Unit tests for elastic expert-map repair, which every survivor computes alone. defines: TestRepairOrphanLogicals, TestLocalRelabelledLogicals |
| [test/registered/unit/elastic_ep/test_fail_scale_graph_recapture.py :L16-L40](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_fail_scale_graph_recapture.py#L16-L40) | .py | doc: A shrink that fails after the mask flip must rebuild decode graphs captured wider. defines: _fail_scale, TestFailScaleGraphRecapture |
| [test/registered/unit/elastic_ep/test_fan_out_straggler.py :L16-L40](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_fan_out_straggler.py#L16-L40) | .py | doc: A reply owed to a call ``set_fan_out`` cut short must not reach the next call. defines: _comm, _call, TestFanOutStraggler |
| [test/registered/unit/elastic_ep/test_fault_heartbeat.py :L22-L46](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_fault_heartbeat.py#L22-L46) | .py | doc: A transport-marked peer is retired once its heartbeat stops moving, including one defines: _MarkingBuffer, TestFaultHeartbeat |
| [test/registered/unit/elastic_ep/test_fault_poll_guard.py :L20-L44](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_fault_poll_guard.py#L20-L44) | .py | doc: The fault detector stands down during any resize: a grow moves the width too. defines: _explode, _rebalance_after_fault, _StateFixture, TestScalePendingGuard, TestRebalanceStandsDownMi… |
| [test/registered/unit/elastic_ep/test_join_tick.py :L21-L45](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_join_tick.py#L21-L45) | .py | doc: The per-forward join tick: which pending states it acts on and which it leaves to defines: _tick, TestFaultRecoveryBackend, TestShrinkTimeout |
| [test/registered/unit/elastic_ep/test_recover_group_symmetry.py :L19-L43](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_recover_group_symmetry.py#L19-L43) | .py | doc: A rank must rejoin exactly the groups its peers readmit it to, or Mooncake mis-sizes defines: FakePg, FakeGroup, RecordingMooncake, _GroupFixture, TestBareFaultRecoveryIsSymmetric, Tes… |
| [test/registered/unit/elastic_ep/test_scale_admission.py :L21-L45](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_scale_admission.py#L21-L45) | .py | doc: Scheduler admission of a /scale_elastic_ep request: the resend of a pending target defines: _scheduler, _admit, TestPendingResend, TestRecoverWidths |
| [test/registered/unit/elastic_ep/test_scale_down_advance.py :L29-L53](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_scale_down_advance.py#L29-L53) | .py | doc: Unit tests for the per-tick scale-down coordinator — no server, no ModelRunner. defines: advance, TestAdvanceScaleDown, TestScaleDownDriverNeedsNoRunner |
| [test/registered/unit/elastic_ep/test_scale_down_state_machine.py :L22-L46](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_scale_down_state_machine.py#L22-L46) | .py | doc: Unit tests for the elastic scale-down FSM, driven through a recording driver stub. defines: make_sm, run, TestScaleDownStateMachine |
| [test/registered/unit/elastic_ep/test_shrink_control_fan_out.py :L22-L46](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_shrink_control_fan_out.py#L22-L46) | .py | doc: Control calls stop waiting on retirees as soon as a shrink starts: a retiree can defines: _Tokenizer, TestShrinkControlFanOut |
| [test/registered/unit/elastic_ep/test_store_barriers.py :L29-L53](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_store_barriers.py#L29-L53) | .py | doc: Elastic EP TCPStore barriers, against a real in-process TCPStore: leader election, defines: StoreBackedTestCase, _post, TestStoreBarrier, TestCohortVote, _share, TestExpertMapInbox |
| [test/registered/unit/elastic_ep/test_topology.py :L28-L52](../../../../OSS/sglang/test/registered/unit/elastic_ep/test_topology.py#L28-L52) | .py | defines: test_attention_topology_mapping_and_complete_boundaries, test_scale_cohort_records_and_validates_attention_topology, test_attention_tp_scale_requires_moe_dense_tp_one, test_incompl… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
