# SRT sampling

**Scope:** python/sglang/srt/sampling · **Tracked files:** 30 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 30 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/sampling/custom_logit_processor.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/sampling/custom_logit_processor.py#L25-L49) | .py | defines: _cache_from_str, CustomLogitProcessor, DisallowedTokensLogitsProcessor, supports_sampling_mask, _open_thinking_start, ThinkingBudgetLogitProcessor, Glm4MoeThinkingBudgetLogitProces… |
| [python/sglang/srt/sampling/grammar_mask.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/sampling/grammar_mask.py#L33-L57) | .py | doc: The grammar mask stage: masks each grammar request's logits row to the defines: build_grammar_mask, apply_grammar_mask |
| [python/sglang/srt/sampling/logit_bias.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/sampling/logit_bias.py#L19-L43) | .py | doc: The logit_bias stage: a dense [bs, vocab] additive bias, built at defines: LogitBiasEntries, build_logit_bias, apply_logit_bias |
| [python/sglang/srt/sampling/penalties.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/sampling/penalties.py#L49-L73) | .py | doc: Sampling-penalty state: per-token output counts and lengths plus the defines: apply_scaling_penalties, _penalty_kinds, uses_penalty, _default_params, PenaltyTables, _RequestParams, _gr… |
| [python/sglang/srt/sampling/sampling_batch_info.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_batch_info.py#L30-L54) | .py | defines: ProcessorEntry, SamplingBatchInfo, need_truncated_sampling |
| [python/sglang/srt/sampling/sampling_mask.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_mask.py#L12-L36) | .py | doc: Host-side transport of output-token sampling masks. defines: SamplingMaskChunk, _chunk_from_buffers, _GrowableArray, SamplingMaskRows |
| [python/sglang/srt/sampling/sampling_observer.py :L22-L44](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_observer.py#L22-L44) | .py | doc: Extension contracts for sampling-time auxiliary response metadata. defines: SamplingObserver |
| [python/sglang/srt/sampling/sampling_observer_pp.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_observer_pp.py#L19-L43) | .py | defines: PipelineParallelAuxiliaryOutput, PipelineParallelSamplingObserver, add_auxiliary_output_to_pp_tensors, pop_auxiliary_output_from_pp_tensors |
| [python/sglang/srt/sampling/sampling_params.py :L68-L92](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_params.py#L68-L92) | .py | doc: Sampling parameters for text generation. defines: get_request_reasoning_end_token_ids, set_request_reasoning_end_token_ids, get_request_reasoning_in_grammar, set_request_reasoning_in_g… |
| [python/sglang/srt/sampling/sampling_params_pool.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_params_pool.py#L37-L61) | .py | doc: Each request's sampling state, one table entry per request slot, addressed by defines: SamplingRows, SamplingParamsPool, _deterministic, _seed, _any_row_with_seed |
| [python/sglang/srt/sampling/sampling_pipeline.py :L58-L82](../../../../OSS/sglang/python/sglang/srt/sampling/sampling_pipeline.py#L58-L82) | .py | doc: The stage order of one sampling step, written once for decode and for every defines: SamplingPipeline, _adjust_before_watermark, _adjust_after_watermark, _custom_logit_processor_stage,… |
| [python/sglang/srt/sampling/stop_regex.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/sampling/stop_regex.py#L35-L59) | .py | doc: Admission checks for stop patterns matched by CPython on the decode path. defines: validate_stop_regex, _check_cost |
| [python/sglang/srt/sampling/verify_accept.py :L11-L33](../../../../OSS/sglang/python/sglang/srt/sampling/verify_accept.py#L11-L33) | .py | doc: What a speculative verify accepted. defines: VerifyAccept |
| [python/sglang/srt/sampling/watermarking/README.md :L1-L25](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/README.md#L1-L25) | .md | Headings: Text watermarking design; Algorithm; Detection; Runtime design; Package layout |
| [python/sglang/srt/sampling/watermarking/__init__.py :L1-L13](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/__init__.py#L1-L13) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/sampling/watermarking/batch_layout.py :L9-L15](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/batch_layout.py#L9-L15) | .py | defines: num_prefill_rows |
| [python/sglang/srt/sampling/watermarking/config.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/config.py#L19-L43) | .py | defines: WatermarkConfigError, WatermarkServerConfig, parse_watermark_key, _read_config_file, load_watermark_config, _is_int, WatermarkRequestConfig, normalize_watermark_request |
| [python/sglang/srt/sampling/watermarking/gumbel/__init__.py](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/gumbel/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/sampling/watermarking/gumbel/adapter.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/gumbel/adapter.py#L30-L54) | .py | doc: The Aaronson-Gumbel watermark behind ``interface``'s contract. defines: _as_signed_int32, GumbelRows, resolve_watermark_request, pool_values, build_rows, request_enabled, make_engine, … |
| [python/sglang/srt/sampling/watermarking/gumbel/algorithm.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/gumbel/algorithm.py#L11-L35) | .py | defines: _rotl32, _murmur3_mix, _fmix32, hash_contexts, _watermark_hash32_torch, _dual_key_a_mask_torch, _log_uniform_from_hash_torch, select_watermark_tokens_torch … |
| [python/sglang/srt/sampling/watermarking/gumbel/detector.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/gumbel/detector.py#L19-L43) | .py | defines: _rotl32, _murmur3_words, hash_context, watermark_hash, position_coin, _gamma_log_survival, WatermarkStatistics, WatermarkDetection … |
| [python/sglang/srt/sampling/watermarking/gumbel/state.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/gumbel/state.py#L14-L38) | .py | defines: WatermarkState |
| [python/sglang/srt/sampling/watermarking/interface.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/interface.py#L24-L48) | .py | doc: The algorithm-neutral contract between the engine and a watermark algorithm. defines: WatermarkRows, SampleWatermarkOutput, SampleWatermark, VerifyWatermark, WatermarkEngine, Watermark… |
| [python/sglang/srt/sampling/watermarking/redaction.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/redaction.py#L20-L44) | .py | defines: redact_watermark_secrets, redact_watermark_command_line |
| [python/sglang/srt/sampling/watermarking/runtime.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/runtime.py#L36-L60) | .py | doc: Engine entry points into the configured watermark algorithm. defines: make_watermark_engine, num_watermark_fields, watermark_pool_values, build_watermark_rows, watermark_request_enable… |
| [python/sglang/srt/sampling/watermarking/synthid/__init__.py](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/synthid/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/sampling/watermarking/synthid/adapter.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/synthid/adapter.py#L31-L55) | .py | defines: SynthIDRows, _resolve_enabled, pool_values, build_rows, request_enabled, _synthid_config, make_engine, SynthIDEngine … |
| [python/sglang/srt/sampling/watermarking/synthid/algorithm.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/synthid/algorithm.py#L31-L55) | .py | defines: _wrap_int64, hash_context, compute_hash_iv, SynthIDConfig, _accumulate_hash_torch, hash_contexts, compute_g_values_torch, synthid_tournament_torch |
| [python/sglang/srt/sampling/watermarking/synthid/state.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/synthid/state.py#L25-L49) | .py | doc: SynthID state per request slot. defines: SynthIDStatePool |
| [python/sglang/srt/sampling/watermarking/synthid/watermark.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/sampling/watermarking/synthid/watermark.py#L34-L58) | .py | doc: SynthID applied to sampling logits. defines: SynthIDWatermark |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
