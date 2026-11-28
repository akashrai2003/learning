# Diffusion tests: unit/weight

**Scope:** python/sglang/multimodal_gen/test/unit/weight · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_component_accuracy_weight_transfer.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_component_accuracy_weight_transfer.py#L9-L33) | .py | defines: _SourceProjectionSet, _TargetProjectionSet, _ConditionalQkvProjectionSet, test_transfer_weights_uses_loaders_for_fused_aliases_and_padding, test_transfer_weights_preserves_unfused_… |
| [python/sglang/multimodal_gen/test/unit/test_parallel_linear_weight_loading.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_parallel_linear_weight_loading.py#L18-L42) | .py | defines: _per_tensor_scale, test_merged_column_parallel_scalar_scale_load_fills_fused_slots, test_qkv_parallel_scalar_scale_load_fills_fused_slots, test_merged_column_parallel_full_scale_ve… |
| [python/sglang/multimodal_gen/test/unit/test_weight_only_fp8_dequant_cache.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_weight_only_fp8_dequant_cache.py#L15-L39) | .py | defines: _make_linear, _reference, TestWeightOnlyFP8DequantCache |
| [python/sglang/multimodal_gen/test/unit/test_weight_readers.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_weight_readers.py#L15-L39) | .py | doc: Which backend reads the checkpoint, and why that choice is not a boolean. defines: TestCapabilities, TestSelection |
| [python/sglang/multimodal_gen/test/unit/test_weight_snapshot.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_weight_snapshot.py#L35-L59) | .py | doc: Snapshot pin allowances follow storage ownership, not request lifetimes. defines: test_manager_pins_once_across_requests_and_strategy_rebuilds, test_partial_budget_preserves_shared_sto… |
| [python/sglang/multimodal_gen/test/unit/test_weight_source.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_weight_source.py#L19-L43) | .py | defines: test_explicit_weight_file_reference_does_not_claim_directories, test_parse_weight_source_accepts_repo_subfolder_and_exact_url, test_parse_weight_source_rejects_conflicting_url_revi… |
| [python/sglang/multimodal_gen/test/unit/test_weight_utils.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_weight_utils.py#L41-L65) | .py | doc: Unit tests for multimodal weight-loading utilities. defines: TestPrecisionVariantSelection, _write_sharded_transformer, TestDitParameterCount, _write_pipeline, TestCheckpointComponentS… |
| [python/sglang/multimodal_gen/test/unit/test_weights_api.py :L34-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_weights_api.py#L34-L46) | .py | doc: A weight endpoint must report a failed scheduler handler, not crash or answer 200. defines: test_failed_handler_reply_is_reported_with_its_message |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
