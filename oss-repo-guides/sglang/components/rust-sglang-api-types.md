# Rust workspace: sglang-api-types

**Scope:** rust/sglang-api-types · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/sglang-api-types/Cargo.toml :L1-L25](../../../../OSS/sglang/rust/sglang-api-types/Cargo.toml#L1-L25) | .toml | Config sections/keys: package, lib, dependencies |
| [rust/sglang-api-types/README.md :L1-L25](../../../../OSS/sglang/rust/sglang-api-types/README.md#L1-L25) | .md | Headings: sglang-api-types crate; Releases and versions |
| [rust/sglang-api-types/src/ext.rs :L11-L35](../../../../OSS/sglang/rust/sglang-api-types/src/ext.rs#L11-L35) | .rs | Rust declarations: stop, kind_name, matched, abort_status, from |
| [rust/sglang-api-types/src/generated/sglang.api.v1.rs :L5-L29](../../../../OSS/sglang/rust/sglang-api-types/src/generated/sglang.api.v1.rs#L5-L29) | .rs | Rust declarations: TokenIds, StringOrList, string_or_list, Value, StringList, StringListOrList, string_list_or_list, Value, StringListList, BoolOrList |
| [rust/sglang-api-types/src/generated/sglang.api.v1.serde.rs :L6-L30](../../../../OSS/sglang/rust/sglang-api-types/src/generated/sglang.api.v1.serde.rs#L6-L30) | .rs | Rust declarations: serialize, deserialize, serialize, deserialize, V, Value, expecting, visit_str, visit_string, visit_seq |
| [rust/sglang-api-types/src/generated/sglang.api.v1.tonic.rs :L2-L26](../../../../OSS/sglang/rust/sglang-api-types/src/generated/sglang.api.v1.tonic.rs#L2-L26) | .rs | Rust declarations: sglang_service_client, SglangServiceClient, connect, new, with_origin, with_interceptor, send_compressed, accept_compressed, max_decoding_message_size, max_encoding_messa… |
| [rust/sglang-api-types/src/lib.rs :L8-L23](../../../../OSS/sglang/rust/sglang-api-types/src/lib.rs#L8-L23) | .rs | Rust declarations: ext, api, v1 |
| [rust/sglang-api-types/testdata/json_parity.json :L1-L25](../../../../OSS/sglang/rust/sglang-api-types/testdata/json_parity.json#L1-L25) | .json | JSON keys: _, cases |
| [rust/sglang-api-types/tests/json_contract.rs :L8-L32](../../../../OSS/sglang/rust/sglang-api-types/tests/json_contract.rs#L8-L32) | .rs | Rust declarations: sp, sampling_defaults_match_hand_written, proto_unset_reads_schema_defaults, sampling_null_resets_default, max_new_tokens_absent_vs_null, sampling_denies_unknown_keys, ge… |
| [rust/sglang-api-types/tests/json_parity.rs :L12-L36](../../../../OSS/sglang/rust/sglang-api-types/tests/json_parity.rs#L12-L36) | .rs | Rust declarations: check, fixtures_decode_to_their_canonical_bytes |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
