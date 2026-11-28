# Diffusion tests: root-files

**Scope:** python/sglang/multimodal_gen/test/root-files · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/test/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/test/partitioning.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/test/partitioning.py#L7-L31) | .py | defines: PartitionItem, partition_items_by_lpt, assign_partition |
| [python/sglang/multimodal_gen/test/quality_tier_admission.py :L50-L74](../../../../OSS/sglang/python/sglang/multimodal_gen/test/quality_tier_admission.py#L50-L74) | .py | doc: Admission checks for a fast path that claims the ``lossless`` tier. defines: ErrorScore, score_against, assert_error_no_worse_than_reference, assert_special_values_match, discrete_flip… |
| [python/sglang/multimodal_gen/test/run_suite.py :L1-L10](../../../../OSS/sglang/python/sglang/multimodal_gen/test/run_suite.py#L1-L10) | .py | doc: Entry point for the AMD/NPU/XPU diffusion lanes. |
| [python/sglang/multimodal_gen/test/test_utils.py :L134-L158](../../../../OSS/sglang/python/sglang/multimodal_gen/test/test_utils.py#L134-L158) | .py | defines: _load_clip_processor_with_roberta_processing_compat, print_value_formatted, print_divider, is_image_url, is_in_ci, get_dynamic_server_port, find_free_port, wait_for_server_health … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
