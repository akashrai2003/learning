# Backends / Native / Passes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/native/passes` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/native/passes/__init__.py#L74`](../../../../OSS/executorch/backends/native/passes/__init__.py#L74) | Graph transformation passes for the native backend. **Symbols:** `get_default_passes` (L74). |
| [`backends/native/passes/_utils.py#L13`](../../../../OSS/executorch/backends/native/passes/_utils.py#L13) | Shared helpers for native backend graph passes. **Symbols:** `_resolve_aten` (L13), `_single_user` (L28), `_fake_tensor` (L32). |
| [`backends/native/passes/fuse_rope.py#L31`](../../../../OSS/executorch/backends/native/passes/fuse_rope.py#L31) | Fuse HuggingFace frequency construction and rotate_half into ``native.rope``. **Symbols:** `_ndim` (L31), `_last_dim_size` (L36), `_half_slice_source` (L44), `_rotate_half_source` (L79), `_other_factor` (L119), `_rope_operands` (L131), `_last_dim_slice` (L162), `_partial_rotary_cat` (L189). |
| [`backends/native/passes/reinplace.py#L43`](../../../../OSS/executorch/backends/native/passes/reinplace.py#L43) | reinplace pass for the native backend. **Symbols:** `backend_inplace_aten_variants` (L43), `NativeReinplacePass` (L59), `call` (L68). |
| [`backends/native/passes/remove_runtime_asserts.py#L16`](../../../../OSS/executorch/backends/native/passes/remove_runtime_asserts.py#L16) | Remove selected export-time guards before native lowering. **Symbols:** `RemoveRuntimeAssertsPass` (L16), `call` (L30), `_redundant` (L47), `_input_dim_ranges` (L82), `_always_true` (L105). |
| [`backends/native/passes/replace_copy_with_alias.py#L18`](../../../../OSS/executorch/backends/native/passes/replace_copy_with_alias.py#L18) | Rewrite functional ``*_copy`` view ops into aliasing view ops. **Symbols:** `_alias_op_for_copy` (L18), `_recompute_view_val` (L64), `resolve` (L83), `_representable_view_val` (L118), `ReplaceCopyWithAliasPass` (L143), `call` (L169). |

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

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
