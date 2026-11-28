# Registered tests: mlx

**Scope:** test/registered/mlx · **Tracked files:** 6 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/mlx/models_e2e/test_gpt_oss_mlx_correctness.py :L88-L112](../../../../OSS/sglang/test/registered/mlx/models_e2e/test_gpt_oss_mlx_correctness.py#L88-L112) | .py | doc: Correctness tests for gpt-oss served on the SGLang MLX backend. defines: _available_gb, TestGptOssMlxCorrectness, TestGptOssMlxReferenceCorrectness |
| [test/registered/mlx/models_e2e/test_qwen2_moe_mlx_correctness.py :L41-L65](../../../../OSS/sglang/test/registered/mlx/models_e2e/test_qwen2_moe_mlx_correctness.py#L41-L65) | .py | defines: TestQwen2MoeMlxCorrectness |
| [test/registered/mlx/models_e2e/test_qwen3_moe_mlx_correctness.py :L40-L64](../../../../OSS/sglang/test/registered/mlx/models_e2e/test_qwen3_moe_mlx_correctness.py#L40-L64) | .py | defines: TestQwen3MoeMlxCorrectness |
| [test/registered/mlx/test_fx_lowering.py :L40-L64](../../../../OSS/sglang/test/registered/mlx/test_fx_lowering.py#L40-L64) | .py | doc: CPU tests for architecture-independent whole-forward FX planning. defines: _kv_commit, _kv_commit_fake, _TinyDecoder, _TinyMlp, _lower_kv_commit, _decoder_registry, test_registry_binds… |
| [test/registered/mlx/test_fx_lowering_schema_parity.py :L50-L74](../../../../OSS/sglang/test/registered/mlx/test_fx_lowering_schema_parity.py#L50-L74) | .py | doc: Schema-driven parity tests for every registered ATen-to-MLX lowering. defines: _t, _positive, _indices, _schema_targets, _override_pool, _generate_cases, _split, _to_mlx … |
| [test/registered/mlx/test_fx_lowering_sdpa.py :L35-L59](../../../../OSS/sglang/test/registered/mlx/test_fx_lowering_sdpa.py#L35-L59) | .py | doc: SDPA semantic parity through the op lowering and the exported executor. defines: _inputs, _to_mlx, _check_lowering, test_sdpa_gqa_repeats_key_and_value_independently, test_sdpa_rejects… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
