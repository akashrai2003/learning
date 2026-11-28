# Manual tests: layers

**Scope:** test/manual/layers · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/layers/moe/bench_mxfp4_sm90_kernels.py :L65-L89](../../../../OSS/sglang/test/manual/layers/moe/bench_mxfp4_sm90_kernels.py#L65-L89) | .py | doc: Benchmark MXFP4 MoE kernels on H100/H200: Marlin vs FlashInfer CUTLASS. defines: Shape, _make_random_mxfp4, _make_topk, build_flashinfer_inputs, build_flashinfer_humming_inputs, make_f… |
| [test/manual/layers/moe/test_moe_runners_1gpu.py :L18-L42](../../../../OSS/sglang/test/manual/layers/moe/test_moe_runners_1gpu.py#L18-L42) | .py | defines: TestMoERunner |
| [test/manual/layers/moe/test_moe_runners_4gpu.py :L14-L38](../../../../OSS/sglang/test/manual/layers/moe/test_moe_runners_4gpu.py#L14-L38) | .py | defines: TestMoERunner4GPU |
| [test/manual/layers/moe/test_simulate_balanced_routing.py :L27-L51](../../../../OSS/sglang/test/manual/layers/moe/test_simulate_balanced_routing.py#L27-L51) | .py | doc: Unit tests for the fused benchmark-only balanced-routing override in defines: _make_round_robin_expert_ids, _alloc, TestSimulateBalancedRouting |
| [test/manual/layers/test_activation.py :L13-L37](../../../../OSS/sglang/test/manual/layers/test_activation.py#L13-L37) | .py | defines: TestGeluAndMul, TestQuickGELU |
| [test/manual/layers/test_engram_peer_shards.py :L33-L57](../../../../OSS/sglang/test/manual/layers/test_engram_peer_shards.py#L33-L57) | .py | doc: Multi-rank check of the DeepSeek-V4.1 engram peer-shard lookup. defines: fill_shard, random_ids, reference, bench, main |
| [test/manual/layers/test_fused_gate_sigmoid_mul_add.py :L19-L43](../../../../OSS/sglang/test/manual/layers/test_fused_gate_sigmoid_mul_add.py#L19-L43) | .py | defines: _reference, seed, test_correctness, test_gate_near_zero, test_inplace_semantics, test_shared_gate_fp32_and_changed_input_graph_replay |
| [test/manual/layers/test_fused_sigmoid_mul.py :L16-L40](../../../../OSS/sglang/test/manual/layers/test_fused_sigmoid_mul.py#L16-L40) | .py | defines: _reference, seed, test_correctness, test_3d_shape, test_strided_gate, test_qwen3_5_moe_target_strided_gate, test_gate_near_zero, test_returns_new_tensor |
| [test/manual/layers/test_layernorm.py :L15-L39](../../../../OSS/sglang/test/manual/layers/test_layernorm.py#L15-L39) | .py | defines: TestRMSNorm, TestGemmaRMSNorm, TestGemma3RMSNorm, TestLayerNorm |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
