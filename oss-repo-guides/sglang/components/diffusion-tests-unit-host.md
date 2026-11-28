# Diffusion tests: unit/host

**Scope:** python/sglang/multimodal_gen/test/unit/host · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/host_sync_guard.py :L53-L77](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/host_sync_guard.py#L53-L77) | .py | doc: Guards that a hot path never blocks the host on the device. defines: _call_site, _is_allowed, no_cuda_sync, assert_no_cuda_sync, _has_bool_index, SyncOnRead, forbid_host_syncs, RecordO… |
| [python/sglang/multimodal_gen/test/unit/test_host_memory_budget.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_host_memory_budget.py#L24-L48) | .py | doc: Pinned host memory is planned against the cgroup cap, not the whole machine. defines: _write_cgroup, _point_at, TestCgroupLimit, _host_has, TestHostCopiesWouldNotFit, TestNestedCgroup,… |
| [python/sglang/multimodal_gen/test/unit/test_host_resident_vocab_table.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_host_resident_vocab_table.py#L18-L42) | .py | doc: A declared vocab table stays in host memory; the gather runs there. defines: _Declared, _Undeclared, _Nested, TestSelection, TestDetachAndRestore |
| [python/sglang/multimodal_gen/test/unit/test_host_spill.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_host_spill.py#L19-L43) | .py | defines: _small_spill_threshold, test_spilled_tensor_is_file_backed_and_reused_after_sealing, test_spill_disables_itself_when_the_disk_is_full, test_fused_weights_are_concatenated_into_the_… |
| [python/sglang/multimodal_gen/test/unit/test_host_sync.py :L45-L69](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_host_sync.py#L45-L69) | .py | doc: The host-sync guards, and the shared hot paths they keep off the host. defines: _on_device, _plain, _read_device_value, _synchronize_explicitly, _calls_a_sync, TestSyncOnRead, TestForb… |
| [python/sglang/multimodal_gen/test/unit/test_varlen_meta_host_build.py :L13-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_varlen_meta_host_build.py#L13-L36) | .py | doc: Host-built varlen metadata must match the mask-based (nonzero) builder. defines: TestHostVarlenMetaEquivalence |
| [python/sglang/multimodal_gen/test/unit/test_video_models_host_sync.py :L45-L69](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_video_models_host_sync.py#L45-L69) | .py | doc: Host-overhead tests of video models without a test file of their own: defines: TestHunyuanVideoRopeUpload, _model_inputs, TestJoyEchoDenoisingHostOverhead |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
