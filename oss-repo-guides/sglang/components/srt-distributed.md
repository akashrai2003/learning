# SRT distributed

**Scope:** python/sglang/srt/distributed · **Tracked files:** 40 · **Revision:** 0d311f2508d8

Parallel groups and collective helpers define rank ownership and cross-device synchronization.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 40 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/distributed/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/srt/distributed/__init__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/distributed/bootstrap.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/distributed/bootstrap.py#L70-L94) | .py | defines: reset_parallel_initialised, _bind_threads_if_cpu, init_parallel_runtime, measure_pre_model_load_memory, _resolve_backend, _resolve_dist_init_method, _set_all_reduce_flags, _set_shm… |
| [python/sglang/srt/distributed/bootstrap_rocm.py :L9-L18](../../../../OSS/sglang/python/sglang/srt/distributed/bootstrap_rocm.py#L9-L18) | .py | doc: Reserve gfx950 runtime memory outside torch's allocator. defines: reserve_runtime_memory |
| [python/sglang/srt/distributed/comm_cleanup.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/distributed/comm_cleanup.py#L9-L33) | .py | doc: Shutdown helper for custom all-reduce communicators. defines: register_comm_cleanup |
| [python/sglang/srt/distributed/communication_op.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/distributed/communication_op.py#L23-L47) | .py | defines: tensor_model_parallel_all_reduce, tensor_model_parallel_quant_all_reduce, tensor_model_parallel_fused_allreduce_rmsnorm, tensor_model_parallel_fused_allreduce_rmsnorm_quant_per_gro… |
| [python/sglang/srt/distributed/communication_tags.py :L5-L17](../../../../OSS/sglang/python/sglang/srt/distributed/communication_tags.py#L5-L17) | .py | defines: P2PTag |
| [python/sglang/srt/distributed/device_communicators/all_reduce_utils.py :L1-L16](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/all_reduce_utils.py#L1-L16) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/distributed/device_communicators/configs/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/configs/__init__.py#L1-L1) | .py | doc: Tuned dispatch configs for device communicators. |
| [python/sglang/srt/distributed/device_communicators/configs/custom_all_reduce_v2.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/configs/custom_all_reduce_v2.py#L18-L42) | .py | doc: Hand-tuned dispatch configs for the JIT custom all-reduce (v2). defines: Range, Heuristic, two_shot_push_slot_bytes, two_shot_push_max_bytes, AllReduceConfig, _pack_heuristic, _sm100_c… |
| [python/sglang/srt/distributed/device_communicators/cuda_wrapper.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/cuda_wrapper.py#L33-L57) | .py | doc: This file is a pure Python wrapper for the cudart library. defines: cudaIpcMemHandle_t, Function, find_loaded_library, CudaRTLibrary |
| [python/sglang/srt/distributed/device_communicators/custom_all_reduce.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/custom_all_reduce.py#L40-L64) | .py | defines: CustomAllreduce, dispatch_custom_allreduce, _enable_register_for_capturing, _use_amd_deterministic_impl |
| [python/sglang/srt/distributed/device_communicators/custom_all_reduce_ops.py :L135-L159](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/custom_all_reduce_ops.py#L135-L159) | .py | defines: _uses_jit_quick_all_reduce |
| [python/sglang/srt/distributed/device_communicators/custom_all_reduce_utils.py :L63-L87](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/custom_all_reduce_utils.py#L63-L87) | .py | defines: update_environment_variables, producer, consumer, can_actually_p2p, gpu_p2p_access_check, with_nvml_context, is_full_nvlink, is_one_nvlink_clique … |
| [python/sglang/srt/distributed/device_communicators/custom_all_reduce_v2.py :L104-L128](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/custom_all_reduce_v2.py#L104-L128) | .py | doc: JIT custom all-reduce (v2) over a decoupled storage plane. defines: _ceil_align, _is_gfx1250, AllReduceChoice, choose_algo, CustomAllReduceV2, can_use_custom_all_reduce_v2 |
| [python/sglang/srt/distributed/device_communicators/dpx_hier_all_reduce.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/dpx_hier_all_reduce.py#L30-L54) | .py | doc: hier_2shot_push for CustomAllReduceV2 on ROCm gfx1250 DPX. defines: _ceil_align, _hier_max_bytes, _fit_hier, _Layout, _layout, DpxHierAllReduce |
| [python/sglang/srt/distributed/device_communicators/gated_transfer.py :L121-L145](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/gated_transfer.py#L121-L145) | .py | doc: Gated background transfers: pause any chunked transfer for foreground ops. defines: Link, _create_event, _relax_capture_mode, _event_done, _reached, _bind_context, _host_word, _Gate … |
| [python/sglang/srt/distributed/device_communicators/gfx1250_fabric.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/gfx1250_fabric.py#L37-L61) | .py | doc: Whether a process group sits in one gfx1250 UALink/UALoE fabric clique. defines: FabricCapability, _parse_int, _parse_int_list, _is_zero_uuid, pci_function0_bus_id, _find_drm_card, rea… |
| [python/sglang/srt/distributed/device_communicators/hpu_communicator.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/hpu_communicator.py#L16-L40) | .py | defines: HpuCommunicator |
| [python/sglang/srt/distributed/device_communicators/kv_transfer_engine.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/kv_transfer_engine.py#L10-L34) | .py | doc: Transport-agnostic RDMA engine interface shared by PD, encoder and diffusion disaggregation. defines: TransferIntent, KVTransferEngine |
| [python/sglang/srt/distributed/device_communicators/mooncake_transfer_engine.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/mooncake_transfer_engine.py#L33-L57) | .py | defines: parse_ib_device_config, get_ib_devices_for_gpu, MooncakeTransferEngine, init_mooncake_transfer_engine, get_mooncake_transfer_engine, _hicache_mooncake_store_uses_rdma, maybe_init_s… |
| [python/sglang/srt/distributed/device_communicators/multicast_all_gather.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/multicast_all_gather.py#L26-L50) | .py | doc: Direct multicast allgather using the existing background-transfer gate. defines: has_multicast_support, MulticastUnavailableError, _multicast_address, MulticastAllGather |
| [python/sglang/srt/distributed/device_communicators/pcie_ipc_ar.py :L90-L114](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/pcie_ipc_ar.py#L90-L114) | .py | doc: FlashInfer PCIe-IPC all-reduce for switch-free intra-node machines. defines: _warn_deterministic_wins, eligible_group, _warn_untuned_dtype, _autotune_disabled, _decode_width, _tune_cac… |
| [python/sglang/srt/distributed/device_communicators/pymscclpp.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/pymscclpp.py#L34-L58) | .py | defines: _MessageSizeRange, _AlgorithmConfig, _DslAlgorithmConfig, _NativeAlgorithmConfig, _CompositeAlgorithmConfig, _adapt_allreduce_packet, _adapt_dsl_message_size_range, _create_native_… |
| [python/sglang/srt/distributed/device_communicators/pynccl.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/pynccl.py#L30-L54) | .py | defines: PyNcclCommunicator |
| [python/sglang/srt/distributed/device_communicators/pynccl_allocator.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/pynccl_allocator.py#L30-L54) | .py | defines: _NcclMemOwner, _release_nccl_window_buffer, allocate_symmetric_buffer, is_symmetric_memory_enabled, set_graph_pool_id, disable_symmetric_memory_context, restore_symmetric_memory_co… |
| [python/sglang/srt/distributed/device_communicators/pynccl_wrapper.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/pynccl_wrapper.py#L39-L63) | .py | defines: find_nccl_library, ncclConfig_t, ncclUniqueId, ncclDataTypeEnum, ncclRedOpTypeEnum, Function, NCCLLibrary |
| [python/sglang/srt/distributed/device_communicators/quick_all_reduce.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/quick_all_reduce.py#L28-L52) | .py | defines: qr_rocm_arch_available, QuickReduceRegime, QuickAllReduce |
| [python/sglang/srt/distributed/device_communicators/ring_simple_all_reduce.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/ring_simple_all_reduce.py#L30-L54) | .py | doc: ring_simple for CustomAllReduceV2 on ROCm gfx1250. defines: RingSimpleAllReduce, HierRingSimpleAllReduce |
| [python/sglang/srt/distributed/device_communicators/shm_broadcast.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/shm_broadcast.py#L33-L57) | .py | defines: ShmRingBuffer, Handle, MessageQueue |
| [python/sglang/srt/distributed/device_communicators/symm_workspace.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/symm_workspace.py#L50-L74) | .py | doc: Per-group symmetric workspace shared by every push/pull communication kernel. defines: _ceil_align, WorkspaceRequest, WorkspaceCapacity, DataPlane, ControlPlane, _Workspace, SymmetricB… |
| [python/sglang/srt/distributed/device_communicators/tent_transfer_engine.py :L56-L80](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/tent_transfer_engine.py#L56-L80) | .py | doc: KVTransferEngine backed by Mooncake's native TENT Python module (`import tent`). defines: _build_tent_config, _deep_merge, _transfer_timeout_ns, _import_tent, _Segment, TentTransferEng… |
| [python/sglang/srt/distributed/device_communicators/torch_symm_mem.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/torch_symm_mem.py#L34-L58) | .py | defines: TorchSymmMemCommunicator |
| [python/sglang/srt/distributed/device_communicators/triton_symm_mem_ag.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/triton_symm_mem_ag.py#L43-L67) | .py | doc: Symmetric-memory ``multimem.st`` all-gather along the hidden (last) dim. defines: _multimem_st_128, _local_ld_128, _get_tid, _get_ntid, _get_flat_tid, _sync_threads, _send_signal, _sen… |
| [python/sglang/srt/distributed/device_communicators/vocab_gather.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/vocab_gather.py#L20-L44) | .py | doc: All-gather of a vocab-parallel row block across a TP group. defines: VocabGather, LocalVocabGather, NcclVocabGather, _alloc_symm, NVLinkVocabGather, _nvlink_lease, _default_symm_rows, … |
| [python/sglang/srt/distributed/device_communicators/xpu_communicator.py :L12-L23](../../../../OSS/sglang/python/sglang/srt/distributed/device_communicators/xpu_communicator.py#L12-L23) | .py | defines: XpuCommunicator |
| [python/sglang/srt/distributed/gated_launch.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/distributed/gated_launch.py#L23-L47) | .py | defines: maybe_wait_for_gated_launch, _wait_until_activated, _GatedLaunchServer, _build_app |
| [python/sglang/srt/distributed/naive_distributed.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/distributed/naive_distributed.py#L12-L36) | .py | defines: NaiveDistributed, get_naive_distributed, set_naive_distributed |
| [python/sglang/srt/distributed/parallel_state.py :L113-L137](../../../../OSS/sglang/python/sglang/srt/distributed/parallel_state.py#L113-L137) | .py | doc: Distributed state. defines: get_world_backend_active_ranks, get_world_backend_ranks, get_torch_distributed_pg_options, GraphCaptureContext, P2PWork, _split_tensor_dict, _get_unique_nam… |
| [python/sglang/srt/distributed/pp_sync_window.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/distributed/pp_sync_window.py#L9-L33) | .py | doc: Bounded window of un-waited sends on a PP-sync channel. defines: _Waitable, PPSyncSendWindow |
| [python/sglang/srt/distributed/utils.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/distributed/utils.py#L35-L59) | .py | defines: set_global_tcp_store, get_global_tcp_store, get_group_rank_size, ensure_divisibility, divide, split_tensor_along_last_dim, get_pp_indices, StatelessProcessGroup |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
