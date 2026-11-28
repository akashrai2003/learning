# Registered tests: kernels/ops/communication

**Scope:** test/registered/kernels/ops/communication · **Tracked files:** 18 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/communication/test_all_reduce_mhc_hip.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_all_reduce_mhc_hip.py#L24-L48) | .py | doc: TP4 all-reduce fused with hc_post on AITER's custom all-reduce buffers: bitwise equal to defines: _get_open_port, _reference, _run, TestAllReduceMhcHip |
| [test/registered/kernels/ops/communication/test_all_reduce_residual_norm.py :L40-L64](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_all_reduce_residual_norm.py#L40-L64) | .py | doc: Push-plane all-reduce + residual add + RMSNorm, plain and MoE-finalize, against defines: _init, _gather, _check, _inputs, test_all_reduce_residual_norm, test_moe_finalize_all_reduce_re… |
| [test/registered/kernels/ops/communication/test_amd_deterministic_allreduce_fixed_order.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_amd_deterministic_allreduce_fixed_order.py#L30-L54) | .py | doc: The deterministic custom all-reduce on ROCm must sum every element over the ranks in defines: _open_port, _order_sensitive, _fixed_order_sum, _worker, test_fixed_rank_order_at_every_si… |
| [test/registered/kernels/ops/communication/test_amd_deterministic_custom_allreduce.py :L34-L58](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_amd_deterministic_custom_allreduce.py#L34-L58) | .py | doc: Test deterministic custom all-reduce kernel behavior with batch size invariance. defines: get_open_port, worker, oversized_worker, run_workers, main, test_deterministic_custom_allreduc… |
| [test/registered/kernels/ops/communication/test_ar_fusion.py :L57-L81](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_ar_fusion.py#L57-L81) | .py | doc: Correctness test for the K3 MNNVL fused all-reduce (ar_fusion) kernels. defines: _precompile, _init_world, _init_nccl_group, _symm_alloc_mc, _init_comm, _init_pool_buf, _device, _int_i… |
| [test/registered/kernels/ops/communication/test_beam_all_reduce.py :L35-L59](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_beam_all_reduce.py#L35-L59) | .py | doc: Beam all-reduce boundary numerics and shared-plane CUDA graph replay. defines: _precompile, TestBeamAllReduce |
| [test/registered/kernels/ops/communication/test_collectives.py :L46-L70](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_collectives.py#L46-L70) | .py | defines: _device, _require_sm100, _init_world, _init_comm, _symmetric_tensor, test_inkling2_fp32_oneshot_matches_multimem, test_all_reduce_push, test_sequence_parallel_collectives … |
| [test/registered/kernels/ops/communication/test_custom_all_reduce.py :L107-L131](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_custom_all_reduce.py#L107-L131) | .py | doc: Correctness test for the JIT custom all-reduce (v2) kernel. defines: _compile_one, _precompile_kernels, _init_cpu_group_once, _init_nccl_group_once, _init_comm_once, _is_gfx1250, _init… |
| [test/registered/kernels/ops/communication/test_dcp_collectives.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_dcp_collectives.py#L26-L50) | .py | doc: Run with python on eight GPUs; validate peer exchange and graph replay. defines: inputs, test_peer_exchange_bits_and_replay, test_flashinfer_dispatch_and_fallback, test_request_ordered… |
| [test/registered/kernels/ops/communication/test_deterministic_reduce_scatter.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_deterministic_reduce_scatter.py#L23-L47) | .py | doc: A token must retain its bits when batch size changes its receiving TP rank. defines: group, test_batch_and_destination_invariance |
| [test/registered/kernels/ops/communication/test_gemma4_ar_fusion.py :L59-L83](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_gemma4_ar_fusion.py#L59-L83) | .py | doc: Gemma-4 fused all-reduce + norm -> residual add -> norm -> per-128 FP8 quant, defines: _Symm, _init, _buffers, _gather, _rows, _rmsnorm, _reference, _inputs … |
| [test/registered/kernels/ops/communication/test_k3_ll_collectives.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_k3_ll_collectives.py#L22-L46) | .py | doc: Kimi-K3's gfx950 TP8 LL all-gather read must match torch.distributed and attn_res_hip. defines: _beyond_ulp, _check_gather_tail_read, _check_rank, TestK3LLCollectives |
| [test/registered/kernels/ops/communication/test_mlu_communicator.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_mlu_communicator.py#L18-L42) | .py | doc: Validate generic SGLang collectives on CNCL, including compiled execution. defines: _compile_collectives, _run_mlu_communicator_worker, TestMLUCommunicator |
| [test/registered/kernels/ops/communication/test_moe_front_ag.py :L40-L64](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_moe_front_ag.py#L40-L64) | .py | doc: Usage:: defines: _init_world, _init_nccl_group, _build_comm, _init_comm, _device, _block, _nccl_ref, _assert_gathered … |
| [test/registered/kernels/ops/communication/test_muse_spark_moe_finalize_all_reduce.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_muse_spark_moe_finalize_all_reduce.py#L29-L53) | .py | doc: Muse Spark TRT-LLM MoE finalize (unpermute + post-expert norm + weighted sum). defines: test_finalize_matches_native |
| [test/registered/kernels/ops/communication/test_quick_allreduce_bf16_range.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_quick_allreduce_bf16_range.py#L23-L47) | .py | defines: _get_open_port, _run_bf16_range_test, _open_comms, _run_jit_bitwise_test, _run_jit_fallback_test, _spawn, TestQuickAllReduceBf16Range |
| [test/registered/kernels/ops/communication/test_symm_mem_all_gather.py :L64-L88](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_symm_mem_all_gather.py#L64-L88) | .py | doc: Correctness test for the symmetric-memory multimem all-gather kernel. defines: _init_cpu_group_once, _init_nccl_group_once, _init_state_once, _nccl_all_gather, test_symm_mem_all_gather |
| [test/registered/kernels/ops/communication/test_tp_qknorm.py :L53-L77](../../../../OSS/sglang/test/registered/kernels/ops/communication/test_tp_qknorm.py#L53-L77) | .py | defines: _compile_one, _precompile_kernels, _init_cpu_group_once, _init_nccl_group_once, _init_comm_once, _all_gather_cat, _rmsnorm_ref, test_tp_qknorm |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
