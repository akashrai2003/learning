# Exir / Program

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `exir/program` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### The compiler-facing manager connects capture to the `.pte` format

This package coordinates transformations of `torch.export.ExportedProgram`; it is not the target runtime. The central route is `ATen ExportedProgram → EdgeProgramManager → ExecutorchProgramManager`. The first route and the combined route have different semantics: [`to_edge`](../../../../OSS/executorch/exir/program/_program.py#L1460-L1538) converts/decomposes and verifies; [`to_edge_transform_and_lower`](../../../../OSS/executorch/exir/program/_program.py#L1318-L1445) is preferred when a backend's partitioner must see ops before generic decomposition removes them.

`EdgeProgramManager.transform` applies passes and verifies transformed graphs. [`to_backend`](../../../../OSS/executorch/exir/program/_program.py#L1699-L1755) asks backend partitioners to tag subgraphs and creates lowered delegate modules. [`to_executorch`](../../../../OSS/executorch/exir/program/_program.py#L1757-L1895) then runs the execution-dialect pass set, memory planning, operator emission and named-data handling. Its result manager owns the final binary assembly, exposed through [`buffer`, `write_to_file`, and `save`](../../../../OSS/executorch/exir/program/_program.py#L2040-L2112).

Treat passes as a compiler pipeline with invariants, not a list of graph edits. The verifier checks the graph dialect; graph signature/state/constraints must still match; backend partition tags must map to real supported nodes; memory planning must include every live value; emitted operators must exist in the target registry. A pass that looks locally correct can still break shape constraints, mutation/alias behavior or delegate boundaries.

For one model, capture graph snapshots at each boundary. Note which ops were decomposed, which are retained, which nodes are delegated, what compile specs/data are attached to delegates, and what the execution plan contains. Keep the eager PyTorch output as a numerical baseline; the final test must use the ExecuTorch runtime as well as graph-level checks.

**Practice:** compare `to_edge` with `to_edge_transform_and_lower` on a backend that has custom operators; state why ordering matters. Then trace one pass through the pass manager and verifier and write the invariant it preserves. Pair this with EXIR program tests and the repo-wide [export walkthrough](../README.md#end-to-end-route-a-export-lower-serialize).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/program/BUCK#L1`](../../../../OSS/executorch/exir/program/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/program/__init__.py#L1`](../../../../OSS/executorch/exir/program/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/program/_fake_program.py#L18`](../../../../OSS/executorch/exir/program/_fake_program.py#L18) | Create a fake exported program. This uses fake tensors for the state dict **Symbols:** `get_fake_program` (L18), `update_to_real_program` (L60). |
| [`exir/program/_program.py#L115`](../../../../OSS/executorch/exir/program/_program.py#L115) | Transforms the program according to the provided passes. **Symbols:** `et_logger` (L115), `decorator` (L116), `wrapper` (L117), `_transform` (L141), `_transform_with_pass_manager` (L168), `_update_exported_program_graph_module` (L201), `_copy_module` (L226), `_create_empty_etrecord` (L241). |
| [`exir/program/test/BUCK#L1`](../../../../OSS/executorch/exir/program/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`exir/program/test/__init__.py`](../../../../OSS/executorch/exir/program/test/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`exir/program/test/test_fake_program.py#L21`](../../../../OSS/executorch/exir/program/test/test_fake_program.py#L21) | Test/support file: get_exported_program, Linear, __init__, forward, TestFakeProgram. Read the fixture, assertion and implementation contract together. **Symbols:** `get_exported_program` (L21), `Linear` (L22), `__init__` (L23), `forward` (L28), `TestFakeProgram` (L38), `setUp` (L39), `test_fake_program` (L42). |
| [`exir/program/test/test_program.py#L46`](../../../../OSS/executorch/exir/program/test/test_program.py#L46) | Test/support file: TestLinear, __init__, forward, _get_random_inputs, TestSDPA. Read the fixture, assertion and implementation contract together. **Symbols:** `TestLinear` (L46), `__init__` (L47), `forward` (L51), `_get_random_inputs` (L55), `TestSDPA` (L60), `__init__` (L61), `forward` (L64), `_get_random_inputs` (L68). |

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

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 18: ExecuTorch export, graph lowering and delegation](../../../originals/edge-inference-roadmap/weeks/week-18.md)
- [Module 57 — ExecuTorch Architecture, EXIR, and Backends](../../../originals/pytorch-systems-and-deployment-curriculum/modules/57-executorch-architecture-exir-and-backends.md)
- [Project 05 — Portable Deployment Dossier](../../../originals/pytorch-systems-and-deployment-curriculum/projects/05-portable-deployment-dossier.md)

### Combined weekly plans
- [Week 29: ExecuTorch export and a host edge baseline](../../../weeks/week-29.md)
- [Week 30: Android NDK, JNI and native execution](../../../weeks/week-30.md)
