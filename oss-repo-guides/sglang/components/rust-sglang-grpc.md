# Rust workspace: sglang-grpc

**Scope:** rust/sglang-grpc · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/sglang-grpc/Cargo.toml :L1-L25](../../../../OSS/sglang/rust/sglang-grpc/Cargo.toml#L1-L25) | .toml | Config sections/keys: package, package.metadata.sglang, lib, dependencies, dev-dependencies, features |
| [rust/sglang-grpc/pyproject.toml :L1-L18](../../../../OSS/sglang/rust/sglang-grpc/pyproject.toml#L1-L18) | .toml | Config sections/keys: build-system, project, tool.maturin |
| [rust/sglang-grpc/src/bridge.rs :L14-L38](../../../../OSS/sglang/rust/sglang-grpc/src/bridge.rs#L14-L38) | .rs | Rust declarations: ResponseChunk, is_terminal, ResponseData, BridgeStateRef, BridgeState, TerminalError, message, ChunkSendStatus, EngineStateChangedCallback, __call__ |
| [rust/sglang-grpc/src/bridge/tests.rs :L4-L9](../../../../OSS/sglang/rust/sglang-grpc/src/bridge/tests.rs#L4-L9) | .rs | Rust declarations: terminal_error_messages_include_request_id |
| [rust/sglang-grpc/src/lib.rs :L1-L25](../../../../OSS/sglang/rust/sglang-grpc/src/lib.rs#L1-L25) | .rs | Rust declarations: bridge, server, tokenizers, utils, GrpcServerHandle, shutdown, is_alive, bind_listener, start_server_thread, start_metadata_server |
| [rust/sglang-grpc/src/server.rs :L21-L45](../../../../OSS/sglang/rust/sglang-grpc/src/server.rs#L21-L45) | .rs | Rust declarations: SglangServiceImpl, MetadataService, get_server_info, StreamResult, EngineStatePublisher, new, subscribe, publish_current, build_engine_state_snapshot, resolve_max_message… |
| [rust/sglang-grpc/src/server/tests.rs :L14-L38](../../../../OSS/sglang/rust/sglang-grpc/src/server/tests.rs#L14-L38) | .rs | Rust declarations: openai_status_code_uses_forwarded_status_when_present, openai_status_code_falls_back_when_missing_or_invalid, terminal_error_status_maps_channel_full_to_resource_exhauste… |
| [rust/sglang-grpc/src/tokenizers.rs :L4-L28](../../../../OSS/sglang/rust/sglang-grpc/src/tokenizers.rs#L4-L28) | .rs | Rust declarations: TokenizerBackend, name, encode, decode, HuggingFaceTokenizerBackend, from_file, name, encode, decode, RustTokenizer |
| [rust/sglang-grpc/src/utils/mod.rs :L1-L8](../../../../OSS/sglang/rust/sglang-grpc/src/utils/mod.rs#L1-L8) | .rs | Rust declarations: py_utils, request_utils |
| [rust/sglang-grpc/src/utils/py_utils.rs :L4-L28](../../../../OSS/sglang/rust/sglang-grpc/src/utils/py_utils.rs#L4-L28) | .rs | Rust declarations: json_value_to_py, json_map_to_pydict, py_value_to_json_string, json_encode_string, tests |
| [rust/sglang-grpc/src/utils/py_utils/tests.rs :L4-L8](../../../../OSS/sglang/rust/sglang-grpc/src/utils/py_utils/tests.rs#L4-L8) | .rs | Rust declarations: fallback_string_is_json_encoded |
| [rust/sglang-grpc/src/utils/request_utils.rs :L4-L28](../../../../OSS/sglang/rust/sglang-grpc/src/utils/request_utils.rs#L4-L28) | .rs | Rust declarations: regex_escape_literal, sampling_params_to_map, insert_generation_controls, trace_headers_to_json, insert_disaggregated_params, prost_value_to_json, prost_struct_to_json, i… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
