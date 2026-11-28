# Python package: test/server fixtures

**Scope:** python/sglang/test/server_fixtures · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/server_fixtures/default_fixture.py :L19-L43](../../../../OSS/sglang/python/sglang/test/server_fixtures/default_fixture.py#L19-L43) | .py | defines: openai_api_env, DefaultServerBase |
| [python/sglang/test/server_fixtures/disaggregation_fixture.py :L36-L60](../../../../OSS/sglang/python/sglang/test/server_fixtures/disaggregation_fixture.py#L36-L60) | .py | defines: configure_nixl_pd_backend, assert_process_healthy, PDDisaggregationServerBase, find_sgl_router_binary, sgl_router_command, popen_launch_sgl_router, _get_available_ib_devices, get_r… |
| [python/sglang/test/server_fixtures/dsa_mtp_fixture.py :L32-L56](../../../../OSS/sglang/python/sglang/test/server_fixtures/dsa_mtp_fixture.py#L32-L56) | .py | doc: DSA model + MTP (EAGLE) speculative-decoding server fixture. defines: DsaMtpEvalConfigDefaults, DsaMtpServerBase |
| [python/sglang/test/server_fixtures/eagle_fixture.py :L26-L50](../../../../OSS/sglang/python/sglang/test/server_fixtures/eagle_fixture.py#L26-L50) | .py | defines: EagleServerBase |
| [python/sglang/test/server_fixtures/hybrid_attn_backend_fixture.py :L42-L66](../../../../OSS/sglang/python/sglang/test/server_fixtures/hybrid_attn_backend_fixture.py#L42-L66) | .py | doc: Hybrid attention-backend (FA3 prefill + FlashInfer decode) test fixture. defines: TestHybridAttnBackendBase |
| [python/sglang/test/server_fixtures/mmmu_fixture.py :L19-L43](../../../../OSS/sglang/python/sglang/test/server_fixtures/mmmu_fixture.py#L19-L43) | .py | defines: MMMUServerBase |
| [python/sglang/test/server_fixtures/ngram_fixture.py :L40-L64](../../../../OSS/sglang/python/sglang/test/server_fixtures/ngram_fixture.py#L40-L64) | .py | doc: NGRAM speculative-decoding server fixture. defines: NgramServerBase |
| [python/sglang/test/server_fixtures/pcg_spec_fixture.py :L28-L52](../../../../OSS/sglang/python/sglang/test/server_fixtures/pcg_spec_fixture.py#L28-L52) | .py | doc: Piecewise CUDA Graph + speculative decoding test fixture. defines: PCGSpecBase |
| [python/sglang/test/server_fixtures/rust_mm_transport_fixture.py :L61-L85](../../../../OSS/sglang/python/sglang/test/server_fixtures/rust_mm_transport_fixture.py#L61-L85) | .py | doc: Server fixture for the Rust server's multimodal feature hand-off matrix. defines: chat_prompt, solid_image_data_url, rust_server_extension_installed, RustMmTransportServerBase |
| [python/sglang/test/server_fixtures/spec_eagle_fixture.py :L43-L67](../../../../OSS/sglang/python/sglang/test/server_fixtures/spec_eagle_fixture.py#L43-L67) | .py | doc: Unified EAGLE/EAGLE3 speculative-decoding server fixture. defines: SpecEagleServerBase, Eagle3Base, EagleLlama2Base |
| [python/sglang/test/server_fixtures/standalone_fixture.py :L31-L55](../../../../OSS/sglang/python/sglang/test/server_fixtures/standalone_fixture.py#L31-L55) | .py | doc: STANDALONE speculative-decoding server fixture. defines: StandaloneServerBase |
| [python/sglang/test/server_fixtures/streaming_session_fixture.py :L84-L108](../../../../OSS/sglang/python/sglang/test/server_fixtures/streaming_session_fixture.py#L84-L108) | .py | doc: Streaming-session test fixture. defines: _make_token_sized_ids, _abort_repro_generate, _abort_repro_run_all, _async_generate, _concurrent_logprob_run, _stress_run_all, StreamingSession… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
