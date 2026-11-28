# SRT rust server

**Scope:** python/sglang/srt/rust_server · **Tracked files:** 6 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/rust_server/config.py :L66-L90](../../../../OSS/sglang/python/sglang/srt/rust_server/config.py#L66-L90) | .py | doc: Configuration and CPU placement for the embedded Rust server. defines: _build_server_args, vlm_warmup_image_base64, request_log_settings, _openai_model_fields, _request_log_targets, _b… |
| [python/sglang/srt/rust_server/multimodal.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/rust_server/multimodal.py#L21-L45) | .py | doc: Multimodal support for the embedded Rust server. defines: RustMmSpec, RustMmFamily, rust_mm_family_for, _ModalityTable, settle_shm_buffers, MmTransportStats, RustMmProcessor |
| [python/sglang/srt/rust_server/parity.py :L184-L208](../../../../OSS/sglang/python/sglang/srt/rust_server/parity.py#L184-L208) | .py | doc: Which configuration the Python frontend reads that Rust-server mode defines: config_subgroups, _is_config_root, _config_chain, _string_arg, _is_os_environ, _alias_binding, _scope_alias… |
| [python/sglang/srt/rust_server/server.py :L107-L131](../../../../OSS/sglang/python/sglang/srt/rust_server/server.py#L107-L131) | .py | doc: Embedded Rust server lifecycle for the scheduler. defines: _is_loopback, _rendezvous_is_loopback, drain_notify_name, claim_sigterm_before_compiles, _is_plain_dp, listener_port_offset, … |
| [python/sglang/srt/rust_server/shutdown.py :L72-L96](../../../../OSS/sglang/python/sglang/srt/rust_server/shutdown.py#L72-L96) | .py | doc: Main-process side of the Rust server's SIGTERM drain. defines: RustServerSigtermDrain |
| [python/sglang/srt/rust_server/warmups.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/rust_server/warmups.py#L45-L69) | .py | doc: Rust-mode ``--warmups``, which the Python HTTP server runs in its lifespan. defines: rust_server_warmup_names, check_rust_server_warmups, _warmup_timeout, _WarmupsStopped, _ListenerCli… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
