# Backends / Qualcomm / Utils

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/qualcomm/utils` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/utils/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/utils/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/utils/check_qnn_version.py#L15`](../../../../OSS/executorch/backends/qualcomm/utils/check_qnn_version.py#L15) | Returns the platform-specific shared library filename for a QNN library. **Symbols:** `get_qnn_lib_name` (L15), `_get_qnn_host_lib_dir_name` (L22), `_get_sdk_build_id` (L30), `QnnSdkRootNotSet` (L40), `get_sdk_build_id` (L49), `describe_sdk_build_id` (L58), `is_qnn_sdk_version_less_than` (L70), `is_qnn_sdk_version_greater_than` (L92). |
| [`backends/qualcomm/utils/constants.py#L1`](../../../../OSS/executorch/backends/qualcomm/utils/constants.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/qualcomm/utils/qnn_manager_lifecycle.py#L27`](../../../../OSS/executorch/backends/qualcomm/utils/qnn_manager_lifecycle.py#L27) | Retrieves the QnnManager instance active for the current QnnManagerContext invocation. **Symbols:** `QnnManagerRegistry` (L27), `__init__` (L28), `get_or_create_qnn_manager` (L31), `destroy_all` (L55), `_get_target_option` (L71), `QnnManagerContext` (L104), `get_current_qnn_manager` (L128). |
| [`backends/qualcomm/utils/qnn_sdk_setup.py#L28`](../../../../OSS/executorch/backends/qualcomm/utils/qnn_sdk_setup.py#L28) | Making the Qualcomm SDK usable, on the paths that need it. **Symbols:** `setup_qnn_sdk` (L28), `_setup_qnn_sdk_locked` (L44), `_is_linux_x86` (L115), `_install_qnn_sdk` (L125), `disable_mkldnn_on_amd` (L150), `_host_is_amd` (L173), `_read_cpu_vendor` (L183). |
| [`backends/qualcomm/utils/targets.bzl#L3`](../../../../OSS/executorch/backends/qualcomm/utils/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`backends/qualcomm/utils/utils.py#L86`](../../../../OSS/executorch/backends/qualcomm/utils/utils.py#L86) | Class used to partition out unwanted graph nodes. **Symbols:** `_AnnotationSkipper` (L86), `__init__` (L111), `should_delegate` (L121), `should_skip` (L124), `is_node_supported` (L127), `qnn_edge_config` (L150), `convert_linear_to_conv2d` (L156), `Conv2D` (L157). |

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
