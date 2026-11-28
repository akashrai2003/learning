# Registered tests: unit/mem cache/kv

**Scope:** test/registered/unit/mem_cache/kv · **Tracked files:** 14 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/mem_cache/kv/test_chain_plan.py :L33-L57](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_chain_plan.py#L33-L57) | .py | doc: The chain planner answers exactly whether a demand fits, for any chain. defines: _band, _fixed_extent, _chain, _random_chain, _options, _exists, _random_demands, _instances … |
| [test/registered/unit/mem_cache/kv/test_composite_sub_pool.py :L46-L70](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_composite_sub_pool.py#L46-L70) | .py | doc: Composite sub-pools: the parts one lifetime group declares share one paged unit. defines: _PartView, _PagedRows, _TokenRows, _Blobs, _state, _composite_decls, _build, TestComposition … |
| [test/registered/unit/mem_cache/kv/test_declared_parts.py :L67-L91](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_declared_parts.py#L67-L91) | .py | doc: Declared payloads preserve identity through reset, relocation and checkpointing. defines: _RequestKV, _StateRequestKV, _build, TestDeclaredParts |
| [test/registered/unit/mem_cache/kv/test_dsa_page_layout.py :L37-L61](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_dsa_page_layout.py#L37-L61) | .py | doc: The DSA page of a unified composite unit: every layer's FP8 latent rows, defines: _rows, _decls, TestPageArithmetic, TestViewsOverTheArena |
| [test/registered/unit/mem_cache/kv/test_forward_state_slots.py :L34-L58](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_forward_state_slots.py#L34-L58) | .py | doc: Late readers of a forward use the slots it resolved, not the slots of requests defines: _Forward, TestLateReadsUseTheForwardSlots, TestRelayedCommitSlots, TestMegakernelOwnState |
| [test/registered/unit/mem_cache/kv/test_fresh_process_imports.py :L27-L41](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_fresh_process_imports.py#L27-L41) | .py | doc: Each KV storage module imports on its own, in a fresh interpreter. defines: TestFreshProcessImports |
| [test/registered/unit/mem_cache/kv/test_host_layout.py :L26-L50](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_host_layout.py#L26-L50) | .py | doc: Host layout construction preserves persistent rows and storage page bytes. defines: _unpinned, TestHostLayouts |
| [test/registered/unit/mem_cache/kv/test_import_order.py :L55-L79](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_import_order.py#L55-L79) | .py | doc: The KV storage package imports downward only. defines: _layer, _module_name, _type_checking_lines, _package_imports, upward_imports, TestImportOrder |
| [test/registered/unit/mem_cache/kv/test_ple_state_coordinates.py :L27-L51](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_ple_state_coordinates.py#L27-L51) | .py | doc: PLE side states share physical working and tracking rows with recurrent state. defines: TestPLEStateCoordinates |
| [test/registered/unit/mem_cache/kv/test_request_demand.py :L43-L67](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_request_demand.py#L43-L67) | .py | doc: A request's demand: the window bound covers the rows the scheduler's own defines: _WindowCache, _decode_reserve, _retired_peak, TestWindowDemandUnderRetirement, TestWindowDemandUnderPa… |
| [test/registered/unit/mem_cache/kv/test_request_rows.py :L33-L57](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_request_rows.py#L33-L57) | .py | doc: Request-row states of a unified pool: what a table reset frees and ends, and defines: _storage, _req, _active, _parked, _streaming_session, _finished_turn, TestRowStates, TestHeldRowPr… |
| [test/registered/unit/mem_cache/kv/test_request_window_memory.py :L18-L42](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_request_window_memory.py#L18-L42) | .py | doc: Declared request windows retain packed bytes and reset row ownership. defines: TestRequestWindowMemory |
| [test/registered/unit/mem_cache/kv/test_state_entry_alignment.py :L32-L56](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_state_entry_alignment.py#L32-L56) | .py | doc: State consumers keep aligned temporal rows as entry payloads compose. defines: replay_plan, TestStateEntryAlignment |
| [test/registered/unit/mem_cache/kv/test_uncached_state_share.py :L16-L40](../../../../OSS/sglang/test/registered/unit/mem_cache/kv/test_uncached_state_share.py#L16-L40) | .py | doc: A unified pool without a radix cache sizes state for the requests it defines: TestUncachedStateShare |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
