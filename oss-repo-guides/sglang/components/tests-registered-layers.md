# Registered tests: layers

**Scope:** test/registered/layers · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/layers/mamba/conftest.py :L11-L19](../../../../OSS/sglang/test/registered/layers/mamba/conftest.py#L11-L19) | .py | defines: _init_mamba_ssu_backend |
| [test/registered/layers/mamba/test_causal_conv1d.py :L31-L55](../../../../OSS/sglang/test/registered/layers/mamba/test_causal_conv1d.py#L31-L55) | .py | defines: causal_conv1d_ref, causal_conv1d_update_ref, test_causal_conv1d_branches_from_cloned_query_state, causal_conv1d_opcheck_fn, test_causal_conv1d_update, test_causal_conv1d_update_wit… |
| [test/registered/layers/mamba/test_mamba2_mixer.py :L38-L62](../../../../OSS/sglang/test/registered/layers/mamba/test_mamba2_mixer.py#L38-L62) | .py | defines: test_mixer2_gated_norm_multi_gpu, mixer2_gated_norm_tensor_parallel |
| [test/registered/layers/mamba/test_mamba_slot_fused.py :L41-L65](../../../../OSS/sglang/test/registered/layers/mamba/test_mamba_slot_fused.py#L41-L65) | .py | doc: Unit tests for the fused conv-slot clear/copy kernels defines: _triton_device, TestMambaSlotFusedWarmup, _make_convs, _envelope_views, _ref_clear, _ref_copy, TestMambaSlotFused |
| [test/registered/layers/mamba/test_mamba_ssm.py :L23-L47](../../../../OSS/sglang/test/registered/layers/mamba/test_mamba_ssm.py#L23-L47) | .py | defines: selective_state_update_ref, test_verify_intermediate_state_row_stride, test_selective_state_update, test_selective_state_update_with_batch_indices, test_selective_state_update_with… |
| [test/registered/layers/mamba/test_mamba_ssm_ssd.py :L32-L56](../../../../OSS/sglang/test/registered/layers/mamba/test_mamba_ssm_ssd.py#L32-L56) | .py | defines: segsum, ssd_minimal_discrete, generate_random_inputs, generate_continuous_batched_examples, test_mamba_chunk_scan_single_example, test_mamba_chunk_scan_cont_batch, test_mamba_chunk… |
| [test/registered/layers/test_layernorm_fusion.py :L16-L40](../../../../OSS/sglang/test/registered/layers/test_layernorm_fusion.py#L16-L40) | .py | defines: TestRMSNormInputShape, TestGemma3RMSNormInputShape, TestRMSNormFp8QuantFusion |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
