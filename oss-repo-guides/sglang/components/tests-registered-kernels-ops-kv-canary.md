# Registered tests: kernels/ops/kv canary

**Scope:** test/registered/kernels/ops/kv_canary · **Tracked files:** 13 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/kv_canary/test_canary_info_fuzz.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_canary_info_fuzz.py#L30-L54) | .py | defines: _random_sampler, _random_chain_buf, _run_one, test_canary_info_kernel_per_row_matches_reference, test_canary_info_kernel_linear_acceptance_matches_reference |
| [test/registered/kernels/ops/kv_canary/test_canary_info_hand.py :L40-L64](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_canary_info_hand.py#L40-L64) | .py | defines: _golden, _i64, _stamped_buf, _sampler_tensors, _run, _run_per_row, test_three_slot_chain_matches_host_golden, test_kernel_output_is_accepted_by_checker … |
| [test/registered/kernels/ops/kv_canary/test_const_sync.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_const_sync.py#L24-L48) | .py | defines: _camel_to_upper_snake, _decode, _parse_constexpr_ints, _parse_enum_class, test_int_consts_sync, test_enums_sync |
| [test/registered/kernels/ops/kv_canary/test_kernel_config.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_kernel_config.py#L44-L68) | .py | defines: _build_verify_plan_5_entries, _build_write_fixtures, _build_plan_fixtures, test_verify_byte_equal_across_repeated_launches_10x, test_write_byte_equal_across_repeated_launches_10x, … |
| [test/registered/kernels/ops/kv_canary/test_pipeline_e2e.py :L50-L74](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_pipeline_e2e.py#L50-L74) | .py | defines: _run_pipeline, _run_both_and_assert_pipeline_equal, _t, _linear_r2t, _zero_no_write_inputs, _contiguous_out_cache_loc, _stamp_linear_prefix, test_pipeline_basic_5_step_single_req … |
| [test/registered/kernels/ops/kv_canary/test_plan_fuzz.py :L35-L59](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_plan_fuzz.py#L35-L59) | .py | defines: PlanFuzzInputs, _draw_random_plan_inputs, _run_one, _summarize, test_plan_fuzz_full_combo |
| [test/registered/kernels/ops/kv_canary/test_plan_hand.py :L32-L56](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_plan_hand.py#L32-L56) | .py | defines: _tensor, _plan_pair, _alloc_for_inputs, _run_label, TestBasicShape, TestSeedSlot, TestPadding, TestSwa … |
| [test/registered/kernels/ops/kv_canary/test_scatter_req_token_ids.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_scatter_req_token_ids.py#L25-L49) | .py | defines: _build_pool, _build_offsets, _build_flat, TestScatterReqTokenIds, TestScatterInputValidation |
| [test/registered/kernels/ops/kv_canary/test_utils.py :L14-L38](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_utils.py#L14-L38) | .py | defines: test_fast_matrix_cases_include_e2e_decode_and_chunked_prefill_scenarios, test_extend_cases_are_bounded_to_scheduler_chunk_size, test_cases_to_x_vals_includes_scenario_axis |
| [test/registered/kernels/ops/kv_canary/test_verify_fuzz.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_verify_fuzz.py#L44-L68) | .py | defines: VerifyFuzzInputs, _draw_random_verify_inputs, _run_one, _summarize, test_verify_fuzz_full_combo |
| [test/registered/kernels/ops/kv_canary/test_verify_hand.py :L69-L93](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_verify_hand.py#L69-L93) | .py | defines: _buf_pair, _stamp_head, _plan_pair_single, _n_violations, _fail_bits, _run_both_verify_no_rkv, _VerifySingleSlotInput, _run_verify_single_slot_byte_equal … |
| [test/registered/kernels/ops/kv_canary/test_write_fuzz.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_write_fuzz.py#L44-L68) | .py | defines: WriteFuzzInputs, _draw_random_write_inputs, _run_one, _summarize, test_write_fuzz_full_combo |
| [test/registered/kernels/ops/kv_canary/test_write_hand.py :L61-L85](../../../../OSS/sglang/test/registered/kernels/ops/kv_canary/test_write_hand.py#L61-L85) | .py | defines: _int32_tensor, _make_default_buf_pair, _run_write, _WriteSingleSlotInput, _RecordingWriteModule, _run_write_single_slot_byte_equal, TestSeedSlot, TestChain … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
