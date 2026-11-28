# Examples / Export

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `examples/export` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/export/qat_pipeline_split/1_prepare.py#L29`](../../../../OSS/executorch/examples/export/qat_pipeline_split/1_prepare.py#L29) | Python module: _build_recipe, run_minimal, run_sliced, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_build_recipe` (L29), `run_minimal` (L38), `run_sliced` (L66), `main` (L125). |
| [`examples/export/qat_pipeline_split/2_qat.py#L24`](../../../../OSS/executorch/examples/export/qat_pipeline_split/2_qat.py#L24) | Python module: _get_quantizer, _run_qat, run, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_get_quantizer` (L24), `_run_qat` (L40), `run` (L139), `main` (L165). |
| [`examples/export/qat_pipeline_split/3_lower.py#L31`](../../../../OSS/executorch/examples/export/qat_pipeline_split/3_lower.py#L31) | Assert delegation occurred and save model.pte. **Symbols:** `_build_recipe` (L31), `_finish` (L40), `run_minimal` (L89), `run_sliced` (L124), `main` (L172). |
| [`examples/export/qat_pipeline_split/4_run.py#L19`](../../../../OSS/executorch/examples/export/qat_pipeline_split/4_run.py#L19) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L19). |
| [`examples/export/qat_pipeline_split/README.md#L1`](../../../../OSS/executorch/examples/export/qat_pipeline_split/README.md#L1) | PYTHON=/path/to/python bash examples/export/qat_pipeline_split/run.sh \ |
| [`examples/export/qat_pipeline_split/model.py#L18`](../../../../OSS/executorch/examples/export/qat_pipeline_split/model.py#L18) | A small conv net for demonstrating PT2E quantization. **Symbols:** `SmallConvNet` (L18), `__init__` (L25), `forward` (L31), `get_model` (L38), `get_example_inputs` (L42), `get_calibration_inputs` (L46). |
| [`examples/export/qat_pipeline_split/run.sh#L1`](../../../../OSS/executorch/examples/export/qat_pipeline_split/run.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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
