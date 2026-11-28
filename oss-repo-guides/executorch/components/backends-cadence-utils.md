# Backends / Cadence / Utils

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/cadence/utils` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cadence/utils/BUCK#L1`](../../../../OSS/executorch/backends/cadence/utils/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/utils/FACTO`](../../../../OSS/executorch/backends/cadence/utils/FACTO) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/cadence/utils/facto_util.py#L30`](../../../../OSS/executorch/backends/cadence/utils/facto_util.py#L30) | Generate valid permutations using only positive dimension indices. **Symbols:** `_positive_valid_dim_list` (L30), `apply_tensor_contraints` (L57), `get_dtype_bytes` (L61), `generate_random_shape_with_byte_limit` (L79), `random_size_constraint` (L119), `apply_scalar_contraints` (L455), `facto_testcase_gen` (L473). |
| [`backends/cadence/utils/gen_header.py#L16`](../../../../OSS/executorch/backends/cadence/utils/gen_header.py#L16) | Python module: gen_header. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `gen_header` (L16). |
| [`backends/cadence/utils/post_compilation.py#L24`](../../../../OSS/executorch/backends/cadence/utils/post_compilation.py#L24) | >>> xt-size dsp_mu_polling_hifi4 --radix=16 -A **Symbols:** `parse_sections` (L24), `xt_objcopy_sections` (L77), `main` (L88). |
| [`backends/cadence/utils/targets.bzl#L9`](../../../../OSS/executorch/backends/cadence/utils/targets.bzl#L9) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L9). |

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
