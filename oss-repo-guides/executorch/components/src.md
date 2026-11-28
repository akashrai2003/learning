# Src

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 22

## Component responsibility

This study unit covers `src` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`src/README.md#L1`](../../../../OSS/executorch/src/README.md#L1) | "executorch" = "src/executorch" |
| [`src/executorch/backends`](../../../../OSS/executorch/src/executorch/backends) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/codegen`](../../../../OSS/executorch/src/executorch/codegen) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/data`](../../../../OSS/executorch/src/executorch/data) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/devtools`](../../../../OSS/executorch/src/executorch/devtools) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/apple`](../../../../OSS/executorch/src/executorch/examples/apple) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/cuda`](../../../../OSS/executorch/src/executorch/examples/cuda) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/llm_pte_finetuning`](../../../../OSS/executorch/src/executorch/examples/llm_pte_finetuning) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/llm_server`](../../../../OSS/executorch/src/executorch/examples/llm_server) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/models`](../../../../OSS/executorch/src/executorch/examples/models) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/nxp`](../../../../OSS/executorch/src/executorch/examples/nxp) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/qualcomm`](../../../../OSS/executorch/src/executorch/examples/qualcomm) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/examples/xnnpack`](../../../../OSS/executorch/src/executorch/examples/xnnpack) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/exir`](../../../../OSS/executorch/src/executorch/exir) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/export`](../../../../OSS/executorch/src/executorch/export) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/extension`](../../../../OSS/executorch/src/executorch/extension) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/frontends`](../../../../OSS/executorch/src/executorch/frontends) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/kernels/portable`](../../../../OSS/executorch/src/executorch/kernels/portable) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/kernels/quantized`](../../../../OSS/executorch/src/executorch/kernels/quantized) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/runtime`](../../../../OSS/executorch/src/executorch/runtime) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/schema`](../../../../OSS/executorch/src/executorch/schema) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`src/executorch/util`](../../../../OSS/executorch/src/executorch/util) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |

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

**Coverage ledger:** 22 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
