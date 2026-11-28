# Examples / Models / Yolo26

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `examples/models/yolo26` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/yolo26/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/yolo26/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/yolo26/README.md#L1`](../../../../OSS/executorch/examples/models/yolo26/README.md#L1) | The demo requires the `ultralytics` package, which depends on `torch` and `torchvision`. Since these packages are already installed as dev dependencies, use `--upgrade-strategy only-if-needed` to avoid version conflicts: |
| [`examples/models/yolo26/__init__.py#L1`](../../../../OSS/executorch/examples/models/yolo26/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/yolo26/export_and_validate.py#L41`](../../../../OSS/executorch/examples/models/yolo26/export_and_validate.py#L41) | Main function to load, quantize, and export an Yolo model model. **Symbols:** `CV2VideoIter` (L41), `__init__` (L42), `__iter__` (L45), `__next__` (L48), `__len__` (L54), `CV2VideoDataset` (L58), `__init__` (L59), `__iter__` (L63). |
| [`examples/models/yolo26/inference.h#L21`](../../../../OSS/executorch/examples/models/yolo26/inference.h#L21) | C/C++/CUDA implementation or interface: Detection, DetectionConfig. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Detection` (L21), `DetectionConfig` (L28). |
| [`examples/models/yolo26/main.cpp#L1`](../../../../OSS/executorch/examples/models/yolo26/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/yolo26/model.py#L15`](../../../../OSS/executorch/examples/models/yolo26/model.py#L15) | Python module: YOLO26Model, __init__, get_eager_model, get_example_inputs. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `YOLO26Model` (L15), `__init__` (L16), `get_eager_model` (L24), `get_example_inputs` (L30). |
| [`examples/models/yolo26/requirements.txt#L1`](../../../../OSS/executorch/examples/models/yolo26/requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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
