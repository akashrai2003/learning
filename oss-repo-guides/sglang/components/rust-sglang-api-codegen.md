# Rust workspace: sglang-api-codegen

**Scope:** rust/sglang-api-codegen · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/sglang-api-codegen/Cargo.toml :L1-L20](../../../../OSS/sglang/rust/sglang-api-codegen/Cargo.toml#L1-L20) | .toml | Config sections/keys: package, [bin, dependencies |
| [rust/sglang-api-codegen/src/emit.rs :L14-L38](../../../../OSS/sglang/rust/sglang-api-codegen/src/emit.rs#L14-L38) | .rs | Rust declarations: emit_serde, item_rust_ty, emit_bare_list, serialize, deserialize, emit_transparent, serialize, deserialize, emit_tuple, serialize |
| [rust/sglang-api-codegen/src/emit_py.rs :L141-L165](../../../../OSS/sglang/rust/sglang-api-codegen/src/emit_py.rs#L141-L165) | .rs | Rust declarations: Shape, Ctx, new, shape, model, full_name, emit_python, py_ident, py_scalar, py_lit |
| [rust/sglang-api-codegen/src/main.rs :L29-L53](../../../../OSS/sglang/rust/sglang-api-codegen/src/main.rs#L29-L53) | .rs | Rust declarations: emit, emit_py, model, Target, main, generate, split_tonic, rustfmt |
| [rust/sglang-api-codegen/src/model.rs :L9-L33](../../../../OSS/sglang/rust/sglang-api-codegen/src/model.rs#L9-L33) | .rs | Rust declarations: Extensions, resolve, opt_bool, opt_enum, opt_str, ScalarTy, rust, DefaultLit, rust, FieldKind |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
