# Backends / Arm / Test / Modules

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/arm/test/modules` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/test/modules/test_gru.py#L21`](../../../../OSS/executorch/backends/arm/test/modules/test_gru.py#L21) | Test/support file: GRU, __init__, forward, get_inputs, SequentialGRU. Read the fixture, assertion and implementation contract together. **Symbols:** `GRU` (L21), `__init__` (L24), `forward` (L47), `get_inputs` (L53), `SequentialGRU` (L70), `__init__` (L71), `forward` (L76), `get_inputs` (L83). |
| [`backends/arm/test/modules/test_lstm.py#L23`](../../../../OSS/executorch/backends/arm/test/modules/test_lstm.py#L23) | Test/support file: LSTMModel, __init__, forward, get_inputs, SequentialLSTMModel. Read the fixture, assertion and implementation contract together. **Symbols:** `LSTMModel` (L23), `__init__` (L24), `forward` (L46), `get_inputs` (L52), `SequentialLSTMModel` (L72), `__init__` (L73), `forward` (L78), `get_inputs` (L88). |
| [`backends/arm/test/modules/test_moe.py#L50`](../../../../OSS/executorch/backends/arm/test/modules/test_moe.py#L50) | Test/support file: _make_moe, test_moe_tosa_FP, test_moe_vgf_no_quant, TensorizedGptOssExperts, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `_make_moe` (L50), `test_moe_tosa_FP` (L75), `test_moe_vgf_no_quant` (L94), `TensorizedGptOssExperts` (L118), `forward` (L136), `_make_gpt_oss_moe` (L168), `test_tensorized_gpt_oss_moe_matches_reference` (L193), `test_tensorized_gpt_oss_moe_tosa_FP` (L213). |
| [`backends/arm/test/modules/test_qwen_delta_gate.py#L17`](../../../../OSS/executorch/backends/arm/test/modules/test_qwen_delta_gate.py#L17) | Test/support file: QwenDeltaGate, __init__, forward, test_qwen_gate_u55_int, test_qwen_gate_u85_int8. Read the fixture, assertion and implementation contract together. **Symbols:** `QwenDeltaGate` (L17), `__init__` (L21), `forward` (L26), `test_qwen_gate_u55_int` (L32), `test_qwen_gate_u85_int8` (L45), `test_qwen_gate_u85_int16` (L58), `test_qwen_gate_vgf_quant` (L72), `test_qwen_gate_tosa_int` (L84). |
| [`backends/arm/test/modules/test_rnn.py#L21`](../../../../OSS/executorch/backends/arm/test/modules/test_rnn.py#L21) | Test/support file: ModuleWithInputs, get_inputs, RNNTanh, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleWithInputs` (L21), `get_inputs` (L22), `RNNTanh` (L25), `__init__` (L28), `forward` (L52), `get_inputs` (L58), `RNNRelu` (L72), `__init__` (L75). |
| [`backends/arm/test/modules/test_static_cache.py#L78`](../../../../OSS/executorch/backends/arm/test/modules/test_static_cache.py#L78) | Test/support file: _initialize_cache_buffers, _prepare_static_cache_pipeline, StaticQuantizedCacheModule, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `_initialize_cache_buffers` (L78), `_prepare_static_cache_pipeline` (L87), `StaticQuantizedCacheModule` (L97), `__init__` (L98), `forward` (L127), `get_inputs` (L135), `StaticCacheModule` (L160), `__init__` (L161). |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
