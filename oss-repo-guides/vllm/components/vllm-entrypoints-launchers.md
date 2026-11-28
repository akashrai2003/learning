# Vllm / Entrypoints / Launchers

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 17

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/launchers` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/launchers/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/launchers/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/launchers/api_server/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/launchers/api_server/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/launchers/api_server/app_state.py#L24`](../../../../OSS/vllm/vllm/entrypoints/launchers/api_server/app_state.py#L24) | Python implementation module: init_app_state. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `init_app_state` (L24). |
| [`vllm/entrypoints/launchers/api_server/entry.py#L35`](../../../../OSS/vllm/vllm/entrypoints/launchers/api_server/entry.py#L35) | Create EngineClient, either: **Symbols:** `build_async_engine_client` (L35), `build_async_engine_client_from_engine_args` (L69), `build_and_serve` (L115), `run_server` (L164), `_interrupt_init` (L170), `run_server_worker` (L179), `main` (L204). |
| [`vllm/entrypoints/launchers/api_server/routers.py#L12`](../../../../OSS/vllm/vllm/entrypoints/launchers/api_server/routers.py#L12) | Python implementation module: register_api_routers. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `register_api_routers` (L12). |
| [`vllm/entrypoints/launchers/app.py#L19`](../../../../OSS/vllm/vllm/entrypoints/launchers/app.py#L19) | Python implementation module: build_app. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `build_app` (L19). |
| [`vllm/entrypoints/launchers/dp_supervisor.py#L42`](../../../../OSS/vllm/vllm/entrypoints/launchers/dp_supervisor.py#L42) | Build the --device-ids value for a DP child process. **Symbols:** `infer_multi_port_external_lb_start_rank` (L42), `validate_multi_port_external_lb_args` (L52), `_build_vllm_dp_server_args` (L118), `_build_device_ids` (L137), `_child_base_url` (L162), `_join_processes_with_timeout` (L172), `_probe_endpoint` (L181), `_build_dp_supervisor_app` (L223). |
| [`vllm/entrypoints/launchers/grpc_server.py#L72`](../../../../OSS/vllm/vllm/entrypoints/launchers/grpc_server.py#L72) | vLLM gRPC Server **Symbols:** `_InflightRpcs` (L72), `__init__` (L82), `intercept_service` (L86), `_done` (L99), `_wait_for_requests` (L103), `_drain_and_stop` (L123), `serve_grpc` (L161), `_force_log` (L246). |
| [`vllm/entrypoints/launchers/launcher.py#L48`](../../../../OSS/vllm/vllm/entrypoints/launchers/launcher.py#L48) | Uvicorn server that never installs its own SIGINT/SIGTERM handlers. **Symbols:** `NoSignalServer` (L48), `__init__` (L61), `capture_signals` (L72), `_publish_load` (L75), `_least_loaded` (L80), `startup` (L85), `_track` (L99), `_accept` (L104). |
| [`vllm/entrypoints/launchers/render/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/launchers/render/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/launchers/render/app_state.py#L22`](../../../../OSS/vllm/vllm/entrypoints/launchers/render/app_state.py#L22) | Initialise FastAPI app state for a CPU-only render server. **Symbols:** `init_render_app_state` (L22). |
| [`vllm/entrypoints/launchers/render/entry.py#L21`](../../../../OSS/vllm/vllm/entrypoints/launchers/render/entry.py#L21) | Build FastAPI app for a CPU-only render server, initialize state, and **Symbols:** `build_and_serve_renderer` (L21), `run_launch_fastapi` (L65), `_interrupt_init` (L70). |
| [`vllm/entrypoints/launchers/run_batch.py#L90`](../../../../OSS/vllm/vllm/entrypoints/launchers/run_batch.py#L90) | Batch transcription request that uses file_url instead of file. **Symbols:** `_get_audio_download_limit_bytes` (L90), `_raise_audio_filesize_limit` (L94), `BatchTranscriptionRequest` (L102), `validate_no_file` (L121), `BatchTranslationRequest` (L132), `validate_no_file` (L151), `BatchRequestInput` (L181), `check_type_for_url` (L206). |
| [`vllm/entrypoints/launchers/utils/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/launchers/utils/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/launchers/utils/constants.py#L1`](../../../../OSS/vllm/vllm/entrypoints/launchers/utils/constants.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/launchers/utils/server_utils.py#L19`](../../../../OSS/vllm/vllm/entrypoints/launchers/utils/server_utils.py#L19) | Get the uvicorn log config based on the provided arguments. **Symbols:** `load_log_config` (L19), `get_uvicorn_log_config` (L32), `lifespan` (L74), `_force_log` (L79). |
| [`vllm/entrypoints/launchers/utils/ssl.py#L15`](../../../../OSS/vllm/vllm/entrypoints/launchers/utils/ssl.py#L15) | A class that monitors SSL certificate files and **Symbols:** `SSLCertRefresher` (L15), `__init__` (L20), `update_ssl_cert_chain` (L33), `update_ssl_ca` (L47), `_watch_files` (L58), `stop` (L71). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 17 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
