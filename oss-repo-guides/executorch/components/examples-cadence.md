# Examples / Cadence

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 15

## Component responsibility

This study unit covers `examples/cadence` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/cadence/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/cadence/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/cadence/models/babyllama.py#L26`](../../../../OSS/executorch/examples/cadence/models/babyllama.py#L26) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L26). |
| [`examples/cadence/models/mobilenet_v2.py#L1`](../../../../OSS/executorch/examples/cadence/models/mobilenet_v2.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/cadence/models/resnet18.py#L1`](../../../../OSS/executorch/examples/cadence/models/resnet18.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/cadence/models/resnet50.py#L1`](../../../../OSS/executorch/examples/cadence/models/resnet50.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/cadence/models/rnnt_encoder.py#L27`](../../../../OSS/executorch/examples/cadence/models/rnnt_encoder.py#L27) | Python module: _TimeReduction, __init__, forward, ConvEmformerEncoder, __init__, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_TimeReduction` (L27), `__init__` (L28), `forward` (L32), `ConvEmformerEncoder` (L45), `__init__` (L46), `forward` (L92), `infer` (L106). |
| [`examples/cadence/models/rnnt_joiner.py#L26`](../../../../OSS/executorch/examples/cadence/models/rnnt_joiner.py#L26) | Python module: Joiner, __init__, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Joiner` (L26), `__init__` (L27), `forward` (L40). |
| [`examples/cadence/models/rnnt_predictor.py#L26`](../../../../OSS/executorch/examples/cadence/models/rnnt_predictor.py#L26) | Python module: Predictor, __init__, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Predictor` (L26), `__init__` (L27), `forward` (L38). |
| [`examples/cadence/models/vision_transformer.py#L1`](../../../../OSS/executorch/examples/cadence/models/vision_transformer.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/cadence/models/wav2vec2.py#L22`](../../../../OSS/executorch/examples/cadence/models/wav2vec2.py#L22) | Python module: main, Wav2Vec2ModelWrapper, __init__, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L22), `Wav2Vec2ModelWrapper` (L25), `__init__` (L26), `forward` (L30). |
| [`examples/cadence/operators/test_add_op.py#L21`](../../../../OSS/executorch/examples/cadence/operators/test_add_op.py#L21) | Test/support file: ATenOpTestCases, test_aten_add_out, AddTensor, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `ATenOpTestCases` (L21), `test_aten_add_out` (L50), `AddTensor` (L53), `__init__` (L54), `forward` (L58), `test_aten_add_scalar_out` (L97), `AddScalar` (L101), `__init__` (L102). |
| [`examples/cadence/operators/test_g3_ops.py#L16`](../../../../OSS/executorch/examples/cadence/operators/test_g3_ops.py#L16) | Test/support file: ATenOpTestCases, run_and_verify, test_g3_add_tensor_out, AddTensor, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `ATenOpTestCases` (L16), `run_and_verify` (L17), `test_g3_add_tensor_out` (L24), `AddTensor` (L29), `__init__` (L30), `forward` (L34), `test_aten_add_Scalar_out` (L44), `AddScalar` (L49). |
| [`examples/cadence/operators/test_quantized_conv1d_op.py#L40`](../../../../OSS/executorch/examples/cadence/operators/test_quantized_conv1d_op.py#L40) | Test/support file: QuantizedConv, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `QuantizedConv` (L40), `__init__` (L41), `forward` (L54). |
| [`examples/cadence/operators/test_quantized_linear_op.py#L30`](../../../../OSS/executorch/examples/cadence/operators/test_quantized_linear_op.py#L30) | Test/support file: QuantizedLinear, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `QuantizedLinear` (L30), `__init__` (L31), `forward` (L35). |
| [`examples/cadence/operators/test_requantize_op.py#L29`](../../../../OSS/executorch/examples/cadence/operators/test_requantize_op.py#L29) | Test/support file: create_tensor_with_dtype, CadenceRequantizeOpCases, test_cadence_requantize_out, QuantModel, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `create_tensor_with_dtype` (L29), `CadenceRequantizeOpCases` (L40), `test_cadence_requantize_out` (L51), `QuantModel` (L61), `__init__` (L62), `forward` (L77). |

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

**Coverage ledger:** 15 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
