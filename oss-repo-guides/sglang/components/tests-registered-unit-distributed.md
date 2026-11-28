# Registered tests: unit/distributed

**Scope:** test/registered/unit/distributed · **Tracked files:** 19 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/distributed/test_attn_cp_tp_broadcast.py :L18-L42](../../../../OSS/sglang/test/registered/unit/distributed/test_attn_cp_tp_broadcast.py#L18-L42) | .py | doc: Broadcasting a DP shard's requests from its (attn-TP 0, attn-CP 0) rank, rank by rank. defines: TestAttnCpTpBroadcast |
| [test/registered/unit/distributed/test_cuda_wrapper.py :L12-L36](../../../../OSS/sglang/test/registered/unit/distributed/test_cuda_wrapper.py#L12-L36) | .py | defines: test_find_loaded_library_prefers_real_cudart_over_tilelang_stub, test_find_loaded_library_strips_deleted_suffix |
| [test/registered/unit/distributed/test_custom_all_reduce_graph_capture_policy.py :L17-L41](../../../../OSS/sglang/test/registered/unit/distributed/test_custom_all_reduce_graph_capture_policy.py#L17-L41) | .py | defines: _published_policy_inputs, test_registered_graph_inputs_policy, test_memory_saver_always_uses_copy_in, test_policy_is_forwarded_to_sglang_custom_allreduce, test_policy_is_forwarded_… |
| [test/registered/unit/distributed/test_custom_all_reduce_v2_capability.py :L17-L41](../../../../OSS/sglang/test/registered/unit/distributed/test_custom_all_reduce_v2_capability.py#L17-L41) | .py | defines: _patch_group, test_topology_capability, test_rocm_runtime_gate, test_rocm_multinode_uses_fabric_clique, test_gfx1250_table_hier_ranges, test_gfx1250_table_picks_measured_best, test… |
| [test/registered/unit/distributed/test_gated_launch.py :L28-L52](../../../../OSS/sglang/test/registered/unit/distributed/test_gated_launch.py#L28-L52) | .py | defines: _fake_world_group, _activate_over_http, _gated_launch_worker, TestGatedLaunchServer, TestWaitUntilActivated, TestMaybeWaitForGatedLaunch |
| [test/registered/unit/distributed/test_gated_transfer.py :L61-L85](../../../../OSS/sglang/test/registered/unit/distributed/test_gated_transfer.py#L61-L85) | .py | doc: Gated background transfers (``gated_transfer``). defines: _fake_gate, TestBracketBookkeeping, TestWatchdogSample, _HostWord, _Blocked, _mark, _release_parked_work, _hold … |
| [test/registered/unit/distributed/test_get_default_distributed_backend.py :L16-L40](../../../../OSS/sglang/test/registered/unit/distributed/test_get_default_distributed_backend.py#L16-L40) | .py | doc: Unit tests for sglang.srt.distributed.parallel_state — no server, no model loading. defines: _OverridingPlatform, _DefaultPlatform, _PrivateUseOnePlatform, TestGetDefaultDistributedBac… |
| [test/registered/unit/distributed/test_gfx1250_fabric.py :L18-L42](../../../../OSS/sglang/test/registered/unit/distributed/test_gfx1250_fabric.py#L18-L42) | .py | defines: _capability, test_read_ualink_sysfs, test_pci_function0_bus_id, test_validate_fabric_clique, test_validate_fabric_clique_counts_dpx_partitions_once, test_probe_fabric_clique_agrees… |
| [test/registered/unit/distributed/test_multicast_all_gather.py :L36-L60](../../../../OSS/sglang/test/registered/unit/distributed/test_multicast_all_gather.py#L36-L60) | .py | doc: Direct multicast allgather: layout, barrier reuse, and foreground progress. defines: TestMulticastAllGatherLayout, _wait_until, _run_multicast, _run_matches_nccl, _WithoutMulticast, _r… |
| [test/registered/unit/distributed/test_multimem_all_gatherer.py :L19-L43](../../../../OSS/sglang/test/registered/unit/distributed/test_multimem_all_gatherer.py#L19-L43) | .py | doc: Unit tests for MultimemAllGatherer's eager state build. defines: _lazy_gatherer, TestMultimemAllGathererPrebuild |
| [test/registered/unit/distributed/test_oot_group_coordinator_hooks.py :L15-L39](../../../../OSS/sglang/test/registered/unit/distributed/test_oot_group_coordinator_hooks.py#L15-L39) | .py | defines: _platform, _no_in_tree_device, _with_platform, test_out_of_tree_platform_chooses_group_device, test_in_tree_unknown_device_falls_back_to_cpu, test_base_platform_defaults, test_pync… |
| [test/registered/unit/distributed/test_parallel_state.py :L58-L82](../../../../OSS/sglang/test/registered/unit/distributed/test_parallel_state.py#L58-L82) | .py | doc: Test file to verify the correctness of parallel group calculations. defines: test_deterministic_reduce_scatter_preserves_input_and_selects_rank_shard, test_deterministic_reduce_scatter… |
| [test/registered/unit/distributed/test_pcie_ipc_ar.py :L27-L51](../../../../OSS/sglang/test/registered/unit/distributed/test_pcie_ipc_ar.py#L27-L51) | .py | doc: Unit tests for the FlashInfer PCIe-IPC all-reduce adapter. defines: _make_comm, TestWorldSizeGate, TestGroupEligibility, TestWorkspaceRelease, TestWorkspaceSizing, TestShapeGuard, Test… |
| [test/registered/unit/distributed/test_pp_comm_overlap.py :L28-L52](../../../../OSS/sglang/test/registered/unit/distributed/test_pp_comm_overlap.py#L28-L52) | .py | defines: FakeStream, FakeEvent, _make_scheduler, _holds_tensor, TestPPCommOverlap |
| [test/registered/unit/distributed/test_pp_sync_send_window.py :L12-L36](../../../../OSS/sglang/test/registered/unit/distributed/test_pp_sync_send_window.py#L12-L36) | .py | doc: Unit tests for srt/distributed/pp_sync_window. defines: _FakeWork, _round, TestPPSyncSendWindow |
| [test/registered/unit/distributed/test_pynccl.py :L17-L41](../../../../OSS/sglang/test/registered/unit/distributed/test_pynccl.py#L17-L41) | .py | doc: Unit tests for PyNccl communicator state transitions. defines: TestPyNcclCommunicatorState |
| [test/registered/unit/distributed/test_symm_mem_registration_watchdog.py :L24-L48](../../../../OSS/sglang/test/registered/unit/distributed/test_symm_mem_registration_watchdog.py#L24-L48) | .py | defines: TestSymmMemRegistrationWatchdog |
| [test/registered/unit/distributed/test_symm_workspace_finalize_order.py :L13-L37](../../../../OSS/sglang/test/registered/unit/distributed/test_symm_workspace_finalize_order.py#L13-L37) | .py | doc: finalize_symm_workspaces() allocates pending workspaces in registration order. defines: _PendingWorkspace, TestFinalizeOrder |
| [test/registered/unit/distributed/test_tent_transfer_engine.py :L17-L41](../../../../OSS/sglang/test/registered/unit/distributed/test_tent_transfer_engine.py#L17-L41) | .py | doc: Unit tests for srt/distributed/device_communicators/tent_transfer_engine.py defines: _make_fake_tent, TestTentTransferEngine, TestTransferEngineSelector |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
