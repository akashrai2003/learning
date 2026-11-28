# Examples / Rl

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 18

## Component responsibility

This guide groups the tracked files owned by `examples/rl` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/rl/batch_invariance/reproducibility_offline.py#L28`](../../../../OSS/vllm/examples/rl/batch_invariance/reproducibility_offline.py#L28) | Demonstrates how to achieve reproducibility in vLLM. **Symbols:** `main` (L28). |
| [`examples/rl/pause_resume/data_parallel_pause_resume.py#L40`](../../../../OSS/vllm/examples/rl/pause_resume/data_parallel_pause_resume.py#L40) | Test pause/resume with Data Parallel (DP) via HTTP API. **Symbols:** `pause_generation` (L40), `resume_generation` (L48), `main` (L56), `generator_thread` (L72), `controller_thread` (L90). |
| [`examples/rl/pause_resume/pause_resume_offline.py#L24`](../../../../OSS/vllm/examples/rl/pause_resume/pause_resume_offline.py#L24) | Test for pause/resume with keep mode. **Symbols:** `main` (L24), `generator_task` (L41), `controller_task` (L56). |
| [`examples/rl/rdt_vllm_serve.py#L25`](../../../../OSS/vllm/examples/rl/rdt_vllm_serve.py#L25) | Driver-side helpers to run the inference fleet as a standard `vllm serve` **Symbols:** `launch_vllm_serve` (L25), `wait_for_server` (L99), `http_generate` (L117), `pause_generation` (L138), `resume_generation` (L142), `shutdown_server` (L146). |
| [`examples/rl/rdt_weight_source.py#L26`](../../../../OSS/vllm/examples/rl/rdt_weight_source.py#L26) | The `WeightSource` for `rlhf_sharded_rdt_small_ep.py`. **Symbols:** `CheckpointNameSource` (L26), `__init__` (L43), `_expand` (L47), `metadata` (L71), `iter_full` (L78). |
| [`examples/rl/rlhf_async_new_apis.py#L68`](../../../../OSS/vllm/examples/rl/rlhf_async_new_apis.py#L68) | Demonstrates async reinforcement learning using vLLM and Ray, **Symbols:** `MyLLM` (L68), `__init__` (L71), `do_generate` (L83), `pause_after_n_tokens` (L97), `TrainModel` (L105), `__init__` (L108), `init_weight_transfer` (L122), `broadcast_weights` (L136). |
| [`examples/rl/rlhf_http_ipc.py#L67`](../../../../OSS/vllm/examples/rl/rlhf_http_ipc.py#L67) | RLHF weight syncing against a `vllm serve` HTTP server, using CUDA IPC for the **Symbols:** `start_vllm_server` (L67), `generate_completions` (L116), `pause_generation` (L130), `resume_generation` (L135), `print_generations` (L140), `main` (L149). |
| [`examples/rl/rlhf_http_ipc_no_vllm.py#L35`](../../../../OSS/vllm/examples/rl/rlhf_http_ipc_no_vllm.py#L35) | CUDA IPC weight sync over HTTP from a trainer that never imports vLLM. **Symbols:** `_BlockVLLM` (L35), `find_spec` (L36), `post` (L65), `generate` (L71), `update_weights` (L83), `send_unpacked` (L102), `send_packed` (L110), `flush` (L128). |
| [`examples/rl/rlhf_http_nccl.py#L61`](../../../../OSS/vllm/examples/rl/rlhf_http_nccl.py#L61) | RLHF weight syncing against a `vllm serve` HTTP server, using NCCL for the **Symbols:** `start_vllm_server` (L61), `generate_completions` (L109), `pause_generation` (L123), `resume_generation` (L128), `get_world_size` (L133), `print_generations` (L140), `main` (L149). |
| [`examples/rl/rlhf_http_nccl_no_vllm.py#L31`](../../../../OSS/vllm/examples/rl/rlhf_http_nccl_no_vllm.py#L31) | NCCL weight sync over HTTP from a trainer that never imports vLLM. **Symbols:** `_BlockVLLM` (L31), `find_spec` (L32), `post` (L62), `PostInBackground` (L68), `__init__` (L71), `run` (L77), `result` (L83), `generate` (L89). |
| [`examples/rl/rlhf_ipc_fsdp_ep.py#L86`](../../../../OSS/vllm/examples/rl/rlhf_ipc_fsdp_ep.py#L86) | RLHF with FSDP2 training and vLLM expert-parallel inference using **CUDA IPC** **Symbols:** `FSDPTrainWorker` (L86), `__init__` (L89), `get_rank` (L115), `get_gpu_ids` (L118), `setup_engine` (L122), `gather_and_broadcast_weights_ipc` (L134), `start_vllm_server` (L139), `generate_completions` (L196). |
| [`examples/rl/rlhf_m2n.py#L55`](../../../../OSS/vllm/examples/rl/rlhf_m2n.py#L55) | RLHF with FSDP2 training and vLLM tensor-parallel inference using **NCCL M2N** **Symbols:** `MyLLM` (L55), `__init__` (L58), `ready` (L62), `FSDPTrainWorker` (L67), `__init__` (L70), `ready` (L93), `setup_engine` (L96), `send_weights` (L127). |
| [`examples/rl/rlhf_nccl_fsdp_ep.py#L75`](../../../../OSS/vllm/examples/rl/rlhf_nccl_fsdp_ep.py#L75) | RLHF with FSDP2 training (4 GPUs) and vLLM expert-parallel inference (4 GPUs). **Symbols:** `FSDPTrainWorker` (L75), `__init__` (L80), `get_rank` (L110), `get_gpu_ids` (L113), `setup_transfer_endpoint` (L119), `setup_engine` (L126), `gather_and_broadcast_weights` (L157), `start_vllm_server` (L168). |
| [`examples/rl/rlhf_nccl_multi_source.py#L48`](../../../../OSS/vllm/examples/rl/rlhf_nccl_multi_source.py#L48) | Dense NCCL weight transfer from two disjoint trainer sources. **Symbols:** `StageSource` (L48), `__init__` (L51), `_owner` (L63), `metadata` (L74), `iter_full` (L82), `MyLLM` (L88), `__init__` (L91), `ready` (L95). |
| [`examples/rl/rlhf_sharded_rdt_small_ep.py#L103`](../../../../OSS/vllm/examples/rl/rlhf_sharded_rdt_small_ep.py#L103) | Sharded-RDT weight sync on FOUR GPUs, one node: 2 FSDP2 trainer ranks -> 2 **Symbols:** `FSDPTrainWorker` (L103), `__init__` (L108), `get_rank` (L128), `setup_engine` (L131), `sync_weights` (L151), `main` (L155), `_free_port` (L209). |
| [`examples/rl/rlhf_sparse_nccl.py#L52`](../../../../OSS/vllm/examples/rl/rlhf_sparse_nccl.py#L52) | Demonstrate checkpoint-coordinate sparse NCCL updates with expert parallelism. **Symbols:** `MyLLM` (L52), `__init__` (L55), `TrainModel` (L63), `__init__` (L66), `init_sparse_engine` (L104), `patch_and_send` (L116), `shutdown_engine` (L154), `launch_llm` (L160). |
| [`examples/rl/routed_experts_e2e.py#L61`](../../../../OSS/vllm/examples/rl/routed_experts_e2e.py#L61) | End-to-end example for routed experts capture with hybrid models. **Symbols:** `InferenceResult` (L61), `_run_async_inference` (L74), `_generate_one` (L96), `run_inference` (L131), `validate_expert_ids` (L163), `validate_shapes` (L178), `compare_token_ids` (L192), `compare_routed_experts` (L232). |
| [`examples/rl/skip_loading_weights_in_engine_init.py#L17`](../../../../OSS/vllm/examples/rl/skip_loading_weights_in_engine_init.py#L17) | Python implementation module: print_prompts_and_outputs, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `print_prompts_and_outputs` (L17), `main` (L27). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 18 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
