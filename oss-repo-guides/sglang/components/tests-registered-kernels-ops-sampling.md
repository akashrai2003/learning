# Registered tests: kernels/ops/sampling

**Scope:** test/registered/kernels/ops/sampling · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/sampling/test_apply_custom_logit_processor.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_apply_custom_logit_processor.py#L15-L39) | .py | defines: TestApplyCustomLogitProcessorCUDA |
| [test/registered/kernels/ops/sampling/test_argmax.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_argmax.py#L16-L40) | .py | defines: _reference, _check, test_argmax_index_dtype, test_argmax_correctness, test_argmax_multi_split, test_argmax_padded_rows, test_argmax_ties_take_lowest_index, test_argmax_signed_zero_… |
| [test/registered/kernels/ops/sampling/test_lm_head_output_dtype.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_lm_head_output_dtype.py#L20-L44) | .py | doc: Preserve close greedy scores without changing LM-head operand precision. defines: TestLMHeadOutputDtype |
| [test/registered/kernels/ops/sampling/test_radix_topk.py :L18-L32](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_radix_topk.py#L18-L32) | .py | defines: test_radix_topk_matches_torch |
| [test/registered/kernels/ops/sampling/test_renorm.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_renorm.py#L19-L43) | .py | defines: runtime_context, test_top_k_renorm_probs, test_top_p_renorm_probs, _flat_distribution, test_top_p_renorm_probs_is_deterministic, test_top_k_renorm_probs_is_deterministic |
| [test/registered/kernels/ops/sampling/test_softmax.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_softmax.py#L18-L42) | .py | defines: TestTemperatureSoftmax |
| [test/registered/kernels/ops/sampling/test_softmax_sample.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_softmax_sample.py#L28-L52) | .py | doc: Fused draft softmax + sample + greedy argmax (`softmax_jit.softmax_sample`). defines: _sm, _generator, _run, _inputs, _probs_tolerance, _assert_probs_close, _check_consistency, _philox… |
| [test/registered/kernels/ops/sampling/test_synthid.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_synthid.py#L25-L49) | .py | defines: _watermark, TestSynthIDKernels |
| [test/registered/kernels/ops/sampling/test_verify_penalties.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_verify_penalties.py#L19-L43) | .py | defines: _assert_bitwise, _req, _requests, _random_parents, _tree_links, _random_tokens, _decode_one_token_at_a_time, _expected … |
| [test/registered/kernels/ops/sampling/test_watermark_selector.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_watermark_selector.py#L24-L48) | .py | defines: test_hash_near_uint32_max_does_not_override_probability, test_fused_force_matches_torch_truncation, test_finite_top_k_fast_path_matches_sort_with_ties, test_finite_top_k_boundary_m… |
| [test/registered/kernels/ops/sampling/test_watermark_state.py :L32-L56](../../../../OSS/sglang/test/registered/kernels/ops/sampling/test_watermark_state.py#L32-L56) | .py | defines: _server_rows, _force, test_repeated_context_and_greedy_bypass, test_low_entropy_bypass_does_not_consume_context, test_retracted_request_restores_context_history, test_speculative_r… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
