# Examples / Models / Mlperf Tiny

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `examples/models/mlperf_tiny` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/mlperf_tiny/BUCK#L1`](../../../../OSS/executorch/examples/models/mlperf_tiny/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/mlperf_tiny/__init__.py#L1`](../../../../OSS/executorch/examples/models/mlperf_tiny/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/mlperf_tiny/deep_autoencoder.py#L14`](../../../../OSS/executorch/examples/models/mlperf_tiny/deep_autoencoder.py#L14) | PyTorch port of the MLPerf Tiny anomaly detection deep autoencoder. **Symbols:** `DeepAutoEncoder` (L14), `__init__` (L15), `forward` (L28), `DeepAutoEncoderModel` (L34), `get_eager_model` (L36), `get_example_inputs` (L39). |
| [`examples/models/mlperf_tiny/ds_cnn.py#L13`](../../../../OSS/executorch/examples/models/mlperf_tiny/ds_cnn.py#L13) | PyTorch reimplementation of the MLCommons Tiny Keyword Spotting DS-CNN model. **Symbols:** `DepthwiseSeparableConv` (L13), `__init__` (L16), `forward` (L32), `DSCNNKWS` (L42), `__init__` (L45), `forward` (L75), `DSCNNKWSModel` (L84), `get_eager_model` (L86). |
| [`examples/models/mlperf_tiny/mobilenet_v1_025.py#L13`](../../../../OSS/executorch/examples/models/mlperf_tiny/mobilenet_v1_025.py#L13) | PyTorch port of the MLPerf Tiny Visual Wake Words MobileNetV1 (width 0.25). **Symbols:** `DepthwiseSeparableConv` (L13), `__init__` (L14), `forward` (L33), `MobileNetV1025` (L44), `__init__` (L47), `forward` (L86), `MobileNetV1025Model` (L96), `get_eager_model` (L98). |
| [`examples/models/mlperf_tiny/resnet8.py#L22`](../../../../OSS/executorch/examples/models/mlperf_tiny/resnet8.py#L22) | MLPerf Tiny CIFAR-10 ResNet-8 model for Arm backend testing. **Symbols:** `_make_conv` (L22), `_ResStage` (L26), `__init__` (L29), `forward` (L52), `ResNet8` (L56), `__init__` (L63), `forward` (L84), `ResNet8Model` (L93). |
| [`examples/models/mlperf_tiny/streaming_wakeword.py#L17`](../../../../OSS/executorch/examples/models/mlperf_tiny/streaming_wakeword.py#L17) | Incremental implementation of the MLPerf Tiny Streaming Wakeword model. **Symbols:** `StreamingDepthwiseSeparableConv` (L17), `__init__` (L20), `forward` (L35), `StreamingWakeWord` (L44), `__init__` (L56), `forward` (L69), `reset` (L77), `StreamingWakeWordModel` (L82). |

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

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
