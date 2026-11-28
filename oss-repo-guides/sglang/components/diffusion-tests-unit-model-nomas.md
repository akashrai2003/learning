# Diffusion tests: unit/model-nomas

**Scope:** python/sglang/multimodal_gen/test/unit/model-nomas · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_nomas.py :L73-L97](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_nomas.py#L73-L97) | .py | doc: Weightless Nomas tests: DiT segment session, pipeline stages and request contracts. defines: tiny_model, test_int8_checkpoint_roundtrip_matches_dequantized_dit, test_int8_transformer_l… |
| [python/sglang/multimodal_gen/test/unit/test_nomas_parallel.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_nomas_parallel.py#L27-L51) | .py | doc: Nomas TP=2 and Ulysses SP=2 reproduce the single-rank segment outputs (2-GPU lane). defines: _condition, _run, _launch, test_tensor_and_sequence_parallel_match_single_rank, _run_window… |
| [python/sglang/multimodal_gen/test/unit/test_nomas_realtime.py :L54-L78](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_nomas_realtime.py#L54-L78) | .py | doc: Nomas realtime contracts: FIFO cache eviction, streaming decode, adapter events. defines: _session, _plain_condition, test_fifo_eviction_matches_upstream_cache_write_order, test_cache_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
