# Diffusion tests: unit/ipc

**Scope:** python/sglang/multimodal_gen/test/unit/ipc · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_ipc_a2a_lifecycle.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ipc_a2a_lifecycle.py#L32-L56) | .py | defines: test_ipc_requires_nvlink_before_mapping_peer_memory, test_ipc_transport_reinitializes_only_for_a_different_rank_pair, test_peer_cuda_device_uses_the_ulysses_group_mapping, test_dro… |
| [python/sglang/multimodal_gen/test/unit/test_ipc_array.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ipc_array.py#L24-L48) | .py | defines: ipc_request, test_spill_large_arrays_round_trips_and_removes_file, test_small_arrays_are_kept_inline, test_large_arrays_are_kept_inline_without_shm, test_spill_removes_temp_file_wh… |
| [python/sglang/multimodal_gen/test/unit/test_ipc_cuda.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ipc_cuda.py#L19-L43) | .py | defines: _require_cuda, test_ipc_handle_pickle_is_much_smaller_than_tensor, test_spill_does_not_mutate_caller_req_tensors, test_detach_attach_keeps_non_cuda_fields, test_cross_process_ipc_r… |
| [python/sglang/multimodal_gen/test/unit/test_ipc_peer_timeout.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ipc_peer_timeout.py#L46-L70) | .py | doc: An expired Ulysses peer wait fails its request after the denoising stage and defines: test_message_names_ranks_peers_paths_and_switches, test_message_decodes_every_site, _Stage, _count… |
| [python/sglang/multimodal_gen/test/unit/test_unipc_sample_transforms.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_unipc_sample_transforms.py#L17-L41) | .py | defines: test_unipc_sample_transforms_and_state, test_unipc_missing_timestep_behavior_is_preserved |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
