# examples: usage

**Scope:** examples/usage · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Runnable examples show API and integration patterns; compare each with server/API tests and lifecycle/error handling.

## How the files collaborate

Read as an executable integration contract: setup/configuration, client call, streamed/non-streamed output, failure behavior and teardown. Compare with the API handler and tests so examples do not teach stale flags or omit resource cleanup.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [examples/usage/modelopt_quantize_and_export.py :L27-L51](../../../../OSS/sglang/examples/usage/modelopt_quantize_and_export.py#L27-L51) | .py | doc: Example: ModelOpt Quantization and Export with SGLang defines: _validate_export, _get_export_info, quantize_and_export_model, deploy_exported_model, main |
| [examples/usage/pi05_segmented_actions/README.md :L1-L25](../../../../OSS/sglang/examples/usage/pi05_segmented_actions/README.md#L1-L25) | .md | Headings: Experimental pi0.5 completion-boundary batching; Run a hardware comparison; Native server (allocate its device separately, e.g. CUDA_VISIBLE_DEVICES).; Segmented server (a separat… |
| [examples/usage/pi05_segmented_actions/compare.py :L15-L39](../../../../OSS/sglang/examples/usage/pi05_segmented_actions/compare.py#L15-L39) | .py | doc: Compare fixed-noise native requests with a concurrent segmented HTTP batch. defines: send, main |
| [examples/usage/pi05_segmented_actions/segmented.json :L1-L3](../../../../OSS/sglang/examples/usage/pi05_segmented_actions/segmented.json#L1-L3) | .json | JSON keys: enable_segmented_actions |
| [examples/usage/reasoning_aware_compression/README.md :L1-L25](../../../../OSS/sglang/examples/usage/reasoning_aware_compression/README.md#L1-L25) | .md | Headings: Reasoning-Aware Compression (RAC); Why; Why this lives in SGLang; Setup; Full run |
| [examples/usage/reasoning_aware_compression/rac_collect_traces.py :L67-L91](../../../../OSS/sglang/examples/usage/reasoning_aware_compression/rac_collect_traces.py#L67-L91) | .py | doc: Phase I of Reasoning-Aware Compression (RAC): collect on-policy chain-of-thought defines: TraceStats, TraceManifest, parse_args, load_rows, build_prompt_token_ids, iter_question_chunks… |
| [examples/usage/reasoning_aware_compression/rac_prune.py :L43-L67](../../../../OSS/sglang/examples/usage/reasoning_aware_compression/rac_prune.py#L43-L67) | .py | doc: Phase II of Reasoning-Aware Compression (RAC): one-shot prune a reasoning model defines: parse_args, load_calibration_sequences, build_calibration_dataloader, build_recipe, measure_spa… |
| [examples/usage/reasoning_aware_compression/rac_serve_and_eval.py :L44-L68](../../../../OSS/sglang/examples/usage/reasoning_aware_compression/rac_serve_and_eval.py#L44-L68) | .py | doc: Phase III of the Reasoning-Aware Compression (RAC) recipe: serve one or more defines: EvalResult, parse_args, extract_boxed, normalize_answer, is_correct, load_problems, build_prompts,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
