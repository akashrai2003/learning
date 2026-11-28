# Examples / Models / Spark X2 5

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `examples/models/spark_x2_5` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/spark_x2_5/BUCK#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/spark_x2_5/README.md#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/README.md#L1) | [Spark-X2.5](https://huggingface.co/collections/XHToken/spark-x25) is a compact, efficient general-purpose language model series developed by [XHToken](https://github.com/XHToken/Spark-X2.5), available in two variants —  |
| [`examples/models/spark_x2_5/__init__.py#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/spark_x2_5/config/spark_x2_5_1_7b_config.json#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/config/spark_x2_5_1_7b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/spark_x2_5/config/spark_x2_5_4b_config.json#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/config/spark_x2_5_4b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/spark_x2_5/config/spark_x2_5_xnnpack_fp32.yaml#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/config/spark_x2_5_xnnpack_fp32.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/spark_x2_5/config/spark_x2_5_xnnpack_q8da4w.yaml#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/config/spark_x2_5_xnnpack_q8da4w.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/spark_x2_5/config/spark_x2_6_1_7b_config.json#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/config/spark_x2_6_1_7b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/spark_x2_5/config/spark_x2_6_4b_config.json#L1`](../../../../OSS/executorch/examples/models/spark_x2_5/config/spark_x2_6_4b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/spark_x2_5/convert_weights.py#L24`](../../../../OSS/executorch/examples/models/spark_x2_5/convert_weights.py#L24) | Convert Spark-X2.5 HF state dict to Meta format. **Symbols:** `spark_x2_5_to_meta` (L24), `load_checkpoint` (L63), `convert_weights` (L95), `main` (L120). |
| [`examples/models/spark_x2_5/test_spark_x2_5.py#L14`](../../../../OSS/executorch/examples/models/spark_x2_5/test_spark_x2_5.py#L14) | Test/support file: _load_json_config, test_spark_x2_5_models_are_registered, test_spark_x2_5_architecture_configs_match_expected_shapes, test_spark_x2_5_xnnpack_q8da4w_config_enables_xnnpack_backend. Read the fixture, assertion and implementation contract together. **Symbols:** `_load_json_config` (L14), `test_spark_x2_5_models_are_registered` (L19), `test_spark_x2_5_architecture_configs_match_expected_shapes` (L34), `test_spark_x2_5_xnnpack_q8da4w_config_enables_xnnpack_backend` (L105). |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
