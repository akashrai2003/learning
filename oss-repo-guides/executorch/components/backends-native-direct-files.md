# Backends / Native Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `backends/native` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/native/BUCK#L1`](../../../../OSS/executorch/backends/native/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/native/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/README.md#L1`](../../../../OSS/executorch/backends/native/README.md#L1) | to_native({"forward": ep_forward, "prefill": ep_prefill}).save("model.ptn") |
| [`backends/native/__init__.py#L17`](../../../../OSS/executorch/backends/native/__init__.py#L17) | EdgeCompileConfig shared by the native export and ET lowering paths. **Symbols:** `get_default_compile_config` (L17). |
| [`backends/native/custom_ops.py#L34`](../../../../OSS/executorch/backends/native/custom_ops.py#L34) | Custom ops for the native backend. **Symbols:** `_check_rope_shapes` (L34), `_rope_fake` (L56), `_rope_impl` (L68), `_check_gated_delta_rule_shapes` (L119), `_gated_delta_rule_fake` (L155), `_compute_dtype` (L172), `_l2norm` (L176), `_gated_delta_rule_impl` (L181). |
| [`backends/native/partitioner.py#L85`](../../../../OSS/executorch/backends/native/partitioner.py#L85) | Native backend partitioner. **Symbols:** `NativeSupportedOperators` (L85), `is_node_supported` (L88), `_is_getitem_supported` (L113), `_branch_graph_module` (L143), `_hop_branch_nodes` (L154), `_submodule_fully_supported` (L168), `NativePartitioner` (L189), `__init__` (L190). |
| [`backends/native/preprocess.py#L58`](../../../../OSS/executorch/backends/native/preprocess.py#L58) | NativeBackend — AOT preprocess for the native portable runtime. **Symbols:** `NativeDelegateInfo` (L58), `_parse_compile_specs` (L73), `NativeBackend` (L108), `preprocess` (L110). |
| [`backends/native/requirements.txt#L1`](../../../../OSS/executorch/backends/native/requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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
