# Backends / Xnnpack / Recipes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `backends/xnnpack/recipes` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/recipes/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/recipes/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/recipes/__init__.py#L1`](../../../../OSS/executorch/backends/xnnpack/recipes/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/xnnpack/recipes/xnnpack_recipe_provider.py#L40`](../../../../OSS/executorch/backends/xnnpack/recipes/xnnpack_recipe_provider.py#L40) | Python module: XNNPACKRecipeProvider, backend_name, get_supported_recipes, create_recipe, _get_xnnpack_lowering_recipe, _build_fp32_recipe. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `XNNPACKRecipeProvider` (L40), `backend_name` (L42), `get_supported_recipes` (L45), `create_recipe` (L48), `_get_xnnpack_lowering_recipe` (L100), `_build_fp32_recipe` (L108), `_build_quantized_recipe` (L115), `_build_torchao_quantized_recipe` (L143). |
| [`backends/xnnpack/recipes/xnnpack_recipe_types.py#L12`](../../../../OSS/executorch/backends/xnnpack/recipes/xnnpack_recipe_types.py#L12) | XNNPACK-specific recipe types **Symbols:** `XNNPackRecipeType` (L12), `get_backend_name` (L36). |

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

**Coverage ledger:** 4 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
