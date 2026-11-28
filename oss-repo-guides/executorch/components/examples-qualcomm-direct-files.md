# Examples / Qualcomm Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `examples/qualcomm` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/qualcomm/BUCK#L1`](../../../../OSS/executorch/examples/qualcomm/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/qualcomm/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/README.md#L1`](../../../../OSS/executorch/examples/qualcomm/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/qualcomm/__init__.py#L1`](../../../../OSS/executorch/examples/qualcomm/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/qualcomm/sample_config.json#L1`](../../../../OSS/executorch/examples/qualcomm/sample_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/qualcomm/targets.bzl#L6`](../../../../OSS/executorch/examples/qualcomm/targets.bzl#L6) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L6). |
| [`examples/qualcomm/test_qualcomm.sh#L1`](../../../../OSS/executorch/examples/qualcomm/test_qualcomm.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`examples/qualcomm/utils.py#L23`](../../../../OSS/executorch/examples/qualcomm/utils.py#L23) | Recursively replaces all instances of `target_class` in `model` with `custom_class`. **Symbols:** `replace_module_with_custom_class` (L23), `extract_init_args_from_instance` (L54), `make_output_dir` (L91), `topk_accuracy` (L97), `solve` (L98), `segmentation_metrics` (L112), `make_confusion` (L113), `histogram` (L114). |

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

**Coverage ledger:** 8 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
