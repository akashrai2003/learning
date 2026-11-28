# Manual tests: mem cache

**Scope:** test/manual/mem_cache · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/mem_cache/gen_unified_layout_golden.py :L29-L53](../../../../OSS/sglang/test/manual/mem_cache/gen_unified_layout_golden.py#L29-L53) | .py | doc: Regenerate unified_layout_golden.json from the unified pool builder. defines: _load_test_module, _floor_terms, _budget_at_floor, _compact, main |
| [test/manual/mem_cache/unified_page_safety_stress.py :L26-L50](../../../../OSS/sglang/test/manual/mem_cache/unified_page_safety_stress.py#L26-L50) | .py | doc: Randomized page-safety stress of the unified KV pool (manual, opt-in). defines: _parse_seeds, _op_json, _one, main |
| [test/manual/mem_cache/unified_trace_compare.py :L37-L61](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_compare.py#L37-L61) | .py | doc: Compare unified allocator implementations on recorded operation traces. defines: _seeds, _configs, _scenarios, _runs, _report, cmd_record, cmd_compare, cmd_pair … |
| [test/manual/mem_cache/unified_trace_scenarios/float_park_and_recentre.json :L1-L20](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/float_park_and_recentre.json#L1-L20) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/float_relocation_closed_gate.json :L1-L21](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/float_relocation_closed_gate.json#L1-L21) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/hicache_reservation.json :L1-L20](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/hicache_reservation.json#L1-L20) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/pending_reuse_behind_gate.json :L1-L25](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/pending_reuse_behind_gate.json#L1-L25) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/segment_frees.json :L1-L17](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/segment_frees.json#L1-L17) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/segment_frees_state_chain.json :L1-L19](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/segment_frees_state_chain.json#L1-L19) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/state_slots_exhausted.json :L1-L17](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/state_slots_exhausted.json#L1-L17) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/tree_joint_reclaim.json :L1-L22](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/tree_joint_reclaim.json#L1-L22) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_trace_scenarios/window_retirement_p64.json :L1-L13](../../../../OSS/sglang/test/manual/mem_cache/unified_trace_scenarios/window_retirement_p64.json#L1-L13) | .json | JSON keys: name, chain, page_size, ops |
| [test/manual/mem_cache/unified_transfer_compare.py :L94-L118](../../../../OSS/sglang/test/manual/mem_cache/unified_transfer_compare.py#L94-L118) | .py | doc: Compare what PD peers and HiCache see of a unified pool between checkouts. defines: _state_pool, _buffer_base, _rel, pd_summary, _register, _pd_record, _static_mamba, build_static … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
