# Diffusion tests: single test file

**Scope:** python/sglang/multimodal_gen/test/single_test_file · **Tracked files:** 25 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 25 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/single_test_file/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/__init__.py#L1-L1) | .py | doc: Standalone multimodal_gen test files run as CI single-file suites. |
| [python/sglang/multimodal_gen/test/single_test_file/bench_flashinfer_ulysses.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/bench_flashinfer_ulysses.py#L35-L59) | .py | doc: Correctness and latency of Wan/H3's actual USP exchange entry points. defines: measure, main |
| [python/sglang/multimodal_gen/test/single_test_file/cli_generate_common.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/cli_generate_common.py#L16-L40) | .py | doc: Common generate cli test, one test for image and video each defines: run_command, check_image_size, CLIBase |
| [python/sglang/multimodal_gen/test/single_test_file/test_ar_models.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_ar_models.py#L43-L67) | .py | doc: End-to-end tests for diffusion models with AR stage. defines: ARCluster, _ARTestBase, TestGLMImage |
| [python/sglang/multimodal_gen/test/single_test_file/test_cosmos3_action_sp_2_gpu.py :L50-L74](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_cosmos3_action_sp_2_gpu.py#L50-L74) | .py | doc: Cosmos3 action tokens under Ulysses sequence parallelism must match one rank. defines: _tiny_config, _forward, _launch, test_action_tokens_match_single_rank_under_ulysses |
| [python/sglang/multimodal_gen/test/single_test_file/test_diffusion_bcg_tp2_zimage_turbo.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_diffusion_bcg_tp2_zimage_turbo.py#L56-L80) | .py | doc: Breakable CUDA graph must register legacy custom all-reduce inputs under TP. defines: TestDiffusionBCGTP2ZImageTurbo |
| [python/sglang/multimodal_gen/test/single_test_file/test_diffusion_bcg_zimage_turbo.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_diffusion_bcg_zimage_turbo.py#L23-L47) | .py | defines: TestDiffusionBCGZImageTurbo |
| [python/sglang/multimodal_gen/test/single_test_file/test_disagg_server.py :L58-L82](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_disagg_server.py#L58-L82) | .py | doc: End-to-end tests for disaggregated diffusion. defines: _wait_for_log, _tail_log, DisaggCluster, _generate_image, _require_gpus, _DisaggTestBase, TestDisaggZImage1Rank, TestDisaggZImage… |
| [python/sglang/multimodal_gen/test/single_test_file/test_dp_serving_2_gpu.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_dp_serving_2_gpu.py#L37-L61) | .py | doc: Data-parallel serving must route, replicate, and agree. defines: _post_generation, _image_md5, TestDpServingTwoGpu |
| [python/sglang/multimodal_gen/test/single_test_file/test_encoder_fold_srt_2_gpu.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_encoder_fold_srt_2_gpu.py#L26-L50) | .py | doc: Two-rank encoder folding must preserve single-rank native output. defines: _tiny_clip_config, _deterministic_state_dict, _clip_checkpoint_weights, _worker, _generate_tiny_sd3, TestEnco… |
| [python/sglang/multimodal_gen/test/single_test_file/test_encoder_fold_srt_linear_2_gpu.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_encoder_fold_srt_linear_2_gpu.py#L20-L44) | .py | doc: A folded encoder must run SRT collectives on its bound TP group. defines: _worker, TestEncoderFoldSrtLinearTwoGpu |
| [python/sglang/multimodal_gen/test/single_test_file/test_flashinfer_ulysses_multi_gpu.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_flashinfer_ulysses_multi_gpu.py#L36-L60) | .py | doc: Run with torchrun --standalone --nproc-per-node=2 (or 4/8) on CUDA. defines: main |
| [python/sglang/multimodal_gen/test/single_test_file/test_generate_i2i.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_generate_i2i.py#L17-L41) | .py | defines: TestQwenImageEditI2I |
| [python/sglang/multimodal_gen/test/single_test_file/test_generate_zimage_turbo_cli.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_generate_zimage_turbo_cli.py#L17-L41) | .py | defines: TestZImageTurboCLI |
| [python/sglang/multimodal_gen/test/single_test_file/test_ipc_a2a_2_gpu.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_ipc_a2a_2_gpu.py#L28-L52) | .py | doc: The CUDA-IPC all-to-all must match NCCL bit for bit. defines: _worker, _tp_worker, TestIpcA2ATwoGpu |
| [python/sglang/multimodal_gen/test/single_test_file/test_ipc_a2a_multi_gpu.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_ipc_a2a_multi_gpu.py#L29-L53) | .py | doc: The copy-engine all-to-all and the pipelined Ulysses attention must match the defines: _attend, _attend_rows, _deny_pidfd_getfd, _worker, _timeout_worker, _run_ranks, TestIpcA2AMultiGp… |
| [python/sglang/multimodal_gen/test/single_test_file/test_nomas_offline.py :L95-L119](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_nomas_offline.py#L95-L119) | .py | doc: Real-weight, single-GPU regression through the public offline API. defines: test_nomas_offline_two_events |
| [python/sglang/multimodal_gen/test/single_test_file/test_pi05_e2e.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_pi05_e2e.py#L25-L49) | .py | defines: _env_int, _env_float, _image, _action_request_kwargs, pi05_generator, _actions, _assert_action_output, test_pi05_python_action_e2e … |
| [python/sglang/multimodal_gen/test/single_test_file/test_pynccl_a2a_capture_2_gpu.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_pynccl_a2a_capture_2_gpu.py#L28-L52) | .py | doc: A pynccl all-to-all must be replay-safe inside a CUDA graph. defines: _worker, TestPyncclA2ACapture |
| [python/sglang/multimodal_gen/test/single_test_file/test_update_weights_from_disk.py :L185-L209](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_update_weights_from_disk.py#L185-L209) | .py | doc: Tests for diffusion `update_weights_from_disk`. defines: _resolve_active_model_pairs, _compute_checksum_from_disk, _clone_model_with_modified_module, _truncate_safetensor, _perturb_saf… |
| [python/sglang/multimodal_gen/test/single_test_file/test_usp_pipelined_attention_multi_gpu.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_usp_pipelined_attention_multi_gpu.py#L25-L49) | .py | doc: Every Ulysses path of USPAttention gives the same bytes with the exchange defines: _worker, _collective_worker, TestUspPipelinedAttentionMultiGpu |
| [python/sglang/multimodal_gen/test/single_test_file/test_usp_replicated_parity_2_gpu.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_usp_replicated_parity_2_gpu.py#L27-L51) | .py | doc: USPAttention replicated prefix/suffix must match a single-rank reference. defines: _worker, TestUSPReplicatedParity |
| [python/sglang/multimodal_gen/test/single_test_file/test_usp_sdpa_sharded_heads_2_gpu.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_usp_sdpa_sharded_heads_2_gpu.py#L29-L53) | .py | doc: Ulysses torch SDPA must match a single rank bit for bit on short sequences. defines: _worker, TestUSPSDPAShardedHeads |
| [python/sglang/multimodal_gen/test/single_test_file/test_vdn_ulysses_exchange_2_gpu.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_vdn_ulysses_exchange_2_gpu.py#L11-L35) | .py | doc: VDN-H3 Ulysses exchange: the field-major row->head all-to-all and its defines: _check, test_exchange_round_trip_two_ranks |
| [python/sglang/multimodal_gen/test/single_test_file/test_wan_vae_parallel_groups_4_gpu.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/single_test_file/test_wan_vae_parallel_groups_4_gpu.py#L32-L56) | .py | doc: Wan VAE communication must follow the group that shards its activations. defines: _worker, test_wan_vae_parallel_groups |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
