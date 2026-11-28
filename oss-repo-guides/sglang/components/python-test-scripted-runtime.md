# Python package: test/scripted runtime

**Scope:** python/sglang/test/scripted_runtime · **Tracked files:** 20 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 20 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/scripted_runtime/__init__.py :L1-L11](../../../../OSS/sglang/python/sglang/test/scripted_runtime/__init__.py#L1-L11) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/scripted_runtime/background_http_poster.py :L16-L40](../../../../OSS/sglang/python/sglang/test/scripted_runtime/background_http_poster.py#L16-L40) | .py | defines: BackgroundHttpPoster |
| [python/sglang/test/scripted_runtime/context/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/__init__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/scripted_runtime/context/api.py :L32-L56](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/api.py#L32-L56) | .py | defines: ScriptedContext |
| [python/sglang/test/scripted_runtime/context/engine.py :L9-L16](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/engine.py#L9-L16) | .py | defines: engine_stats |
| [python/sglang/test/scripted_runtime/context/http_post.py :L16-L40](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/http_post.py#L16-L40) | .py | defines: _http_post_and_await_recv_msg, _http_post_fire_and_forget, _submit_post |
| [python/sglang/test/scripted_runtime/context/kv_pool_exhauster.py :L11-L33](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/kv_pool_exhauster.py#L11-L33) | .py | defines: ScriptedKvPoolExhauster |
| [python/sglang/test/scripted_runtime/context/lifecycle.py :L20-L44](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/lifecycle.py#L20-L44) | .py | defines: _await_control, pause_generation, continue_generation, abort_all, abort, flush_cache |
| [python/sglang/test/scripted_runtime/context/lock_ref_exhauster.py :L14-L38](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/lock_ref_exhauster.py#L14-L38) | .py | defines: ScriptedLockRefExhauster |
| [python/sglang/test/scripted_runtime/context/queries.py :L12-L36](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/queries.py#L12-L36) | .py | defines: _get_all_reqs, list_active_reqs, batch_composition, is_idle, is_fully_idle, last_batch_forward_mode, find_req_by_rid, is_finished … |
| [python/sglang/test/scripted_runtime/context/radix.py :L12-L36](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/radix.py#L12-L36) | .py | defines: get_all_node_hit_counts, get_all_node_lock_refs, _node_lock_ref, get_node_lock_ref, iter_node_handles |
| [python/sglang/test/scripted_runtime/context/req_starter.py :L15-L39](../../../../OSS/sglang/python/sglang/test/scripted_runtime/context/req_starter.py#L15-L39) | .py | defines: ScriptedContextReqStarter |
| [python/sglang/test/scripted_runtime/http_server.py :L48-L72](../../../../OSS/sglang/python/sglang/test/scripted_runtime/http_server.py#L48-L72) | .py | defines: ScriptedHttpServer, _create_oob_error_file, _default_run_timeout_s, _canary_decode_graph_override, _spawn_server_process, _launch_scripted_http_server |
| [python/sglang/test/scripted_runtime/io_struct.py :L10-L34](../../../../OSS/sglang/python/sglang/test/scripted_runtime/io_struct.py#L10-L34) | .py | defines: RunScript, Shutdown, HookReady, ScriptSucceeded, ScriptFailed, OutOfBandError |
| [python/sglang/test/scripted_runtime/req_handle.py :L14-L38](../../../../OSS/sglang/python/sglang/test/scripted_runtime/req_handle.py#L14-L38) | .py | defines: ScriptedReqHandle |
| [python/sglang/test/scripted_runtime/scheduler_hook.py :L49-L73](../../../../OSS/sglang/python/sglang/test/scripted_runtime/scheduler_hook.py#L49-L73) | .py | defines: ScriptedBatchRecord, _drive_engine_through_warmup, _reset_engine_state, ScriptedSchedulerHook, _write_out_of_band_error, _advance_generator |
| [python/sglang/test/scripted_runtime/test_case.py :L9-L28](../../../../OSS/sglang/python/sglang/test/scripted_runtime/test_case.py#L9-L28) | .py | defines: ScriptedTestCase |
| [python/sglang/test/scripted_runtime/tokenizer_recv_proxy.py :L26-L50](../../../../OSS/sglang/python/sglang/test/scripted_runtime/tokenizer_recv_proxy.py#L26-L50) | .py | defines: ScriptedTokenizerRecvProxy |
| [python/sglang/test/scripted_runtime/tree_core_inspection.py :L4-L25](../../../../OSS/sglang/python/sglang/test/scripted_runtime/tree_core_inspection.py#L4-L25) | .py | doc: Use the shared TreeCore inspectors in scripted-runtime test processes. defines: install_tree_core_inspectors |
| [python/sglang/test/scripted_runtime/utils.py :L10-L33](../../../../OSS/sglang/python/sglang/test/scripted_runtime/utils.py#L10-L33) | .py | defines: close_zmq_socket, ensure_script_importable, resolve_fn |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
