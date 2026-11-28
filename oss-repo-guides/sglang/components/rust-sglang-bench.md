# Rust workspace: sglang-bench

**Scope:** rust/sglang-bench · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/sglang-bench/Cargo.toml :L1-L25](../../../../OSS/sglang/rust/sglang-bench/Cargo.toml#L1-L25) | .toml | Config sections/keys: package, package.metadata.sglang, lib, dependencies, dev-dependencies |
| [rust/sglang-bench/README.md :L1-L25](../../../../OSS/sglang/rust/sglang-bench/README.md#L1-L25) | .md | Headings: sglang-bench; Why; Usage; Its own command line. Imports no model tooling, so it starts fast.; Or from the existing entry point, for a caller already on that command line. |
| [rust/sglang-bench/src/args.rs :L15-L39](../../../../OSS/sglang/rust/sglang-bench/src/args.rs#L15-L39) | .rs | Rust declarations: Backend, Protocol, DatasetName, Args, default, api_path, default_port, api, as_str, is_sglang |
| [rust/sglang-bench/src/dataset.rs :L22-L46](../../../../OSS/sglang/rust/sglang-bench/src/dataset.rs#L22-L46) | .rs | Rust declarations: Prompt, DatasetRow, new, needs_corpus, load, random_lens, sample_random, sample_sharegpt, Conversation, Turn |
| [rust/sglang-bench/src/hf.rs :L18-L42](../../../../OSS/sglang/rust/sglang-bench/src/hf.rs#L18-L42) | .rs | Rust declarations: resolve_tokenizer, load_tokenizer, resolve_sharegpt, RepoKind, url_prefix, hub_type, resolve_file, from_hub_cache, download, hf_token |
| [rust/sglang-bench/src/lib.rs :L17-L41](../../../../OSS/sglang/rust/sglang-bench/src/lib.rs#L17-L41) | .rs | Rust declarations: args, dataset, hf, metrics, request, run, run_argv, run_config, run, _bench |
| [rust/sglang-bench/src/metrics.rs :L14-L38](../../../../OSS/sglang/rust/sglang-bench/src/metrics.rs#L14-L38) | .rs | Rust declarations: percentile, mean, std_dev, max, mean_or_nan, std_or_nan, percentile_or_nan, Summary, from_seconds, from_seconds_or_nan |
| [rust/sglang-bench/src/request.rs :L27-L51](../../../../OSS/sglang/rust/sglang-bench/src/request.rs#L27-L51) | .rs | Rust declarations: GrpcClient, RequestOutput, RequestTemplate, body, send, send_grpc, read_stream, StreamState, new, feed |
| [rust/sglang-bench/src/run.rs :L34-L58](../../../../OSS/sglang/rust/sglang-bench/src/run.rs#L34-L58) | .rs | Rust declarations: run_blocking, run, dispatch, warmup, should_flush_cache, flush_cache, profile, retokenize, progress_bar, report_failures |
| [rust/sglang-bench/tests/grpc.rs :L20-L44](../../../../OSS/sglang/rust/sglang-bench/tests/grpc.rs#L20-L44) | .rs | Rust declarations: Mock, ItemStreamOf, ItemStream, GenerateStream, generate, health_check, get_model_info, get_server_info, list_models, detokenize |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
