# Examples / Nxp

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 33

## Component responsibility

This study unit covers `examples/nxp` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/nxp/README.md#L1`](../../../../OSS/executorch/examples/nxp/README.md#L1) | This directory contains examples demonstrating the use of ExecuTorch AoT flow to convert a PyTorch model to ExecuTorch |
| [`examples/nxp/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/analyzing_with_inspector.py#L25`](../../../../OSS/executorch/examples/nxp/analyzing_with_inspector.py#L25) | Metadata parser for Neutron Backend metadata. **Symbols:** `neutron_cycle_converter` (L25), `parse_delegate_metadata` (L30). |
| [`examples/nxp/aot_neutron_compile.py#L86`](../../../../OSS/executorch/examples/nxp/aot_neutron_compile.py#L86) | Find all ops used in the `edge_program` and print them out along with their occurrence counts. **Symbols:** `_print_ops_in_edge_program` (L86), `_get_model_info_from_name` (L114), `_get_arg_parser` (L175), `executorch_program_to_str` (L488). |
| [`examples/nxp/executor_runner/.gitkeep`](../../../../OSS/executorch/examples/nxp/executor_runner/.gitkeep) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`examples/nxp/executor_runner/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/nxp/executor_runner/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/executor_runner/neutron-imxrt700.ini#L1`](../../../../OSS/executorch/examples/nxp/executor_runner/neutron-imxrt700.ini#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/nxp/executor_runner/nxp_executor_runner.cpp#L81`](../../../../OSS/executorch/examples/nxp/executor_runner/nxp_executor_runner.cpp#L81) | C/C++/CUDA implementation or interface: stat, stat, stat, stat, dirent. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `stat` (L81), `stat` (L166), `stat` (L215), `stat` (L247), `dirent` (L327). |
| [`examples/nxp/experimental/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/experimental/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/experimental/cifar_net/BUCK#L1`](../../../../OSS/executorch/examples/nxp/experimental/cifar_net/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/experimental/cifar_net/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/experimental/cifar_net/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/experimental/cifar_net/cifar_net.pth`](../../../../OSS/executorch/examples/nxp/experimental/cifar_net/cifar_net.pth) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`examples/nxp/experimental/cifar_net/cifar_net.py#L28`](../../../../OSS/executorch/examples/nxp/experimental/cifar_net/cifar_net.py#L28) | Get loader for training data. **Symbols:** `CifarNet` (L28), `__init__` (L30), `get_eager_model` (L36), `get_example_inputs` (L39), `get_calibration_inputs` (L46), `_get_first` (L51), `CifarNetModel` (L57), `__init__` (L59). |
| [`examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/build_example.sh#L1`](../../../../OSS/executorch/examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/build_example.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/prepare_model.sh#L1`](../../../../OSS/executorch/examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/prepare_model.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/test_build_from_scratch.sh#L1`](../../../../OSS/executorch/examples/nxp/mcuxpresso/imxrt700/executorch_cifarnet/test_build_from_scratch.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`examples/nxp/models/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/models/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/models/mlperf_tiny/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/models/mlperf_tiny/anomaly_detection/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/anomaly_detection/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/models/mlperf_tiny/anomaly_detection/mlperf_tiny_anomaly_detection.py#L28`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/anomaly_detection/mlperf_tiny_anomaly_detection.py#L28) | MLPerf Tiny Anomaly Detection model (DeepAutoEncoder). **Symbols:** `MLPerfTinyAnomalyDetection` (L28), `__init__` (L51), `input_shape` (L69), `labels` (L73), `_flatten_dataset` (L76), `get_class_from_reconstruction_error` (L99), `_init_dataset` (L112), `_init_eager_model` (L123). |
| [`examples/nxp/models/mlperf_tiny/image_classification/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/image_classification/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/models/mlperf_tiny/image_classification/mlperf_tiny_image_classification.py#L16`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/image_classification/mlperf_tiny_image_classification.py#L16) | MLPerf Tiny image classification model (ResNet-8). **Symbols:** `MLPerfTinyImageClassification` (L16), `input_shape` (L43), `labels` (L47), `_init_eager_model` (L50). |
| [`examples/nxp/models/mlperf_tiny/keyword_spotting/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/keyword_spotting/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/models/mlperf_tiny/keyword_spotting/mlperf_tiny_keyword_spotting.py#L16`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/keyword_spotting/mlperf_tiny_keyword_spotting.py#L16) | MLPerf Tiny keyword spotting model (DS-CNN). **Symbols:** `MLPerfTinyKeywordSpotting` (L16), `input_shape` (L42), `labels` (L46), `_init_weights` (L49), `_init_eager_model` (L55). |
| [`examples/nxp/models/mlperf_tiny/visual_wake_words/__init__.py#L1`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/visual_wake_words/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/nxp/models/mlperf_tiny/visual_wake_words/mlperf_tiny_visual_wake_words.py#L16`](../../../../OSS/executorch/examples/nxp/models/mlperf_tiny/visual_wake_words/mlperf_tiny_visual_wake_words.py#L16) | MLPerf Tiny visual wake words model (MobileNetV1 width 0.25). **Symbols:** `MLPerfTinyVisualWakeWords` (L16), `_calibrate_batch_norm` (L41), `input_shape` (L53), `labels` (L57), `_init_eager_model` (L60). |
| [`examples/nxp/models/mobilenet_v2.py#L19`](../../../../OSS/executorch/examples/nxp/models/mobilenet_v2.py#L19) | MobileNet V2 model. **Symbols:** `MobileNetV2` (L19), `input_shape` (L50), `labels` (L54), `_init_eager_model` (L57), `train_model_fn` (L60). |
| [`examples/nxp/models/mobilenet_v3.py#L12`](../../../../OSS/executorch/examples/nxp/models/mobilenet_v3.py#L12) | MobileNet V3 model. Shares most parameters with MobileNet V2. **Symbols:** `MobileNetV3` (L12), `_init_eager_model` (L20). |
| [`examples/nxp/models/nxp_test_base_model.py#L26`](../../../../OSS/executorch/examples/nxp/models/nxp_test_base_model.py#L26) | Base class NXP test models. **Symbols:** `NXPTestBaseModel` (L26), `__init__` (L44), `_collate_fn` (L70), `_init_eager_model` (L80), `input_shape` (L85), `labels` (L90), `_validate_args` (L93), `get_qat_train_inputs` (L113). |
| [`examples/nxp/run.sh#L1`](../../../../OSS/executorch/examples/nxp/run.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/run_aot_example.sh#L1`](../../../../OSS/executorch/examples/nxp/run_aot_example.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/nxp/setup.sh#L1`](../../../../OSS/executorch/examples/nxp/setup.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 33 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
