# Backends / Qualcomm / Scripts

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/qualcomm/scripts` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/scripts/build.ps1#L1`](../../../../OSS/executorch/backends/qualcomm/scripts/build.ps1#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/scripts/build.sh#L1`](../../../../OSS/executorch/backends/qualcomm/scripts/build.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/scripts/build_utils.sh#L1`](../../../../OSS/executorch/backends/qualcomm/scripts/build_utils.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/scripts/download_qnn_sdk.py#L36`](../../../../OSS/executorch/backends/qualcomm/scripts/download_qnn_sdk.py#L36) | Print a progress line with carriage return (no newline). Not suited for logging. **Symbols:** `_progress` (L36), `_progress_newline` (L41), `_read_qnn_config` (L51), `_get_sdk_dir` (L83), `is_linux_x86` (L91), `_get_staging_dir` (L113), `_atomic_download` (L156), `_reporthook` (L168). |
| [`backends/qualcomm/scripts/install_qnn_sdk.sh#L1`](../../../../OSS/executorch/backends/qualcomm/scripts/install_qnn_sdk.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/scripts/qnn_config.sh#L1`](../../../../OSS/executorch/backends/qualcomm/scripts/qnn_config.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/scripts/sign_library.sh#L1`](../../../../OSS/executorch/backends/qualcomm/scripts/sign_library.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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
