# Diffusion tests: unit/parallel

**Scope:** python/sglang/multimodal_gen/test/unit/parallel · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_cfg_parallel_warmup.py :L93-L117](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cfg_parallel_warmup.py#L93-L117) | .py | doc: Unit tests for the --enable-cfg-parallel warmup fix and guard. defines: _make_bare_scheduler, _make_input_validation_stage, _make_generation_req, _make_validation_server_args, TestWarm… |
| [python/sglang/multimodal_gen/test/unit/test_decoding_stage_parallelism.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_decoding_stage_parallelism.py#L20-L44) | .py | defines: FakeVAE, TestDecodingStageParallelism, TestToUnitRange |
| [python/sglang/multimodal_gen/test/unit/test_sequence_parallel_over_cfg_ranks.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sequence_parallel_over_cfg_ranks.py#L37-L61) | .py | doc: A stage without CFG shards a long enough sequence over the CFG ranks as one Ulysses group. defines: _Sdpa, _ulysses_attention, _check_folded_topology, test_auto_cfg_sp_is_limited_to_me… |
| [python/sglang/multimodal_gen/test/unit/test_vae_spatial_parallel_decode.py :L72-L96](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_vae_spatial_parallel_decode.py#L72-L96) | .py | defines: _DispatchProbeVAE, _fill_halo_rows_on_two_ranks, _gather_heights_on_two_ranks, TestVAESpatialParallelDecode |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
