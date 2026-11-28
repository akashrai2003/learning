# Tools

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 36

## Component responsibility

This study unit covers `tools` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`tools/__init__.py`](../../../../OSS/executorch/tools/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`tools/buck/constraints/BUCK#L1`](../../../../OSS/executorch/tools/buck/constraints/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/Codegen.cmake#L1`](../../../../OSS/executorch/tools/cmake/Codegen.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/Test.cmake#L1`](../../../../OSS/executorch/tools/cmake/Test.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/Utils.cmake#L1`](../../../../OSS/executorch/tools/cmake/Utils.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/__init__.py`](../../../../OSS/executorch/tools/cmake/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`tools/cmake/buck_util.py#L18`](../../../../OSS/executorch/tools/cmake/buck_util.py#L18) | Python module: repo_root_dir, Buck2Runner, __init__, run, get_buck2_version. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `repo_root_dir` (L18), `Buck2Runner` (L27), `__init__` (L28), `run` (L31), `get_buck2_version` (L45). |
| [`tools/cmake/cmake_cache.py#L12`](../../../../OSS/executorch/tools/cmake/cmake_cache.py#L12) | Python module: CacheValue, cmake_boolean_is_true, CMakeCache, __post_init__, get, is_enabled. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `CacheValue` (L12), `cmake_boolean_is_true` (L27), `CMakeCache` (L35), `__post_init__` (L39), `get` (L42), `is_enabled` (L45), `_is_truthy` (L52), `read_cmake_cache` (L58). |
| [`tools/cmake/common/__init__.py#L26`](../../../../OSS/executorch/tools/cmake/common/__init__.py#L26) | Python module: _keep_workspace, _create_file_tree, CMakeTestCase, tearDown, create_workspace, assert_file_content. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_keep_workspace` (L26), `_create_file_tree` (L55), `CMakeTestCase` (L71), `tearDown` (L73), `create_workspace` (L80), `assert_file_content` (L98), `run_cmake` (L105), `assert_cmake_cache` (L131). |
| [`tools/cmake/common/preset.cmake#L1`](../../../../OSS/executorch/tools/cmake/common/preset.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/common/preset_test.py#L12`](../../../../OSS/executorch/tools/cmake/common/preset_test.py#L12) | Python module: TestPreset, test_create_workspace, test_set_option, test_define_overridable_option_invalid_name, test_define_overridable_option_default, test_define_overridable_option_invalid_type. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `TestPreset` (L12), `test_create_workspace` (L14), `test_set_option` (L45), `test_define_overridable_option_invalid_name` (L68), `test_define_overridable_option_default` (L80), `test_define_overridable_option_invalid_type` (L103), `test_define_overridable_option_cli_override` (L115), `test_define_overridable_option_set_override_before` (L136). |
| [`tools/cmake/executorch-backend-dependencies.cmake.in#L1`](../../../../OSS/executorch/tools/cmake/executorch-backend-dependencies.cmake.in#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/executorch-config.cmake#L1`](../../../../OSS/executorch/tools/cmake/executorch-config.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/executorch-wheel-config-version.cmake.in#L1`](../../../../OSS/executorch/tools/cmake/executorch-wheel-config-version.cmake.in#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/executorch-wheel-config.cmake#L1`](../../../../OSS/executorch/tools/cmake/executorch-wheel-config.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/executorch-wheel.pc.in#L1`](../../../../OSS/executorch/tools/cmake/executorch-wheel.pc.in#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/executorch.pc.in#L1`](../../../../OSS/executorch/tools/cmake/executorch.pc.in#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/README.md#L1`](../../../../OSS/executorch/tools/cmake/preset/README.md#L1) | $ cmake --list-presets |
| [`tools/cmake/preset/android.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/android.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/apple_common.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/apple_common.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/arm_baremetal.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/arm_baremetal.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/arm_ethosu_linux.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/arm_ethosu_linux.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/default.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/default.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/esp_baremetal.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/esp_baremetal.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/ios.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/ios.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/linux.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/linux.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/llm.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/llm.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/macos.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/macos.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/mlx.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/mlx.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/profiling.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/profiling.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/pybind.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/pybind.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/riscv64_linux.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/riscv64_linux.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/windows.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/windows.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/preset/zephyr.cmake#L1`](../../../../OSS/executorch/tools/cmake/preset/zephyr.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`tools/cmake/resolve_buck.py#L44`](../../../../OSS/executorch/tools/cmake/resolve_buck.py#L44) | Python module: _buck_version_path, BuckInfo, parse_args, resolve_buck2, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_buck_version_path` (L44), `BuckInfo` (L49), `parse_args` (L83), `resolve_buck2` (L101), `main` (L195). |
| [`tools/wheel/pip_data_bin_init.py.in#L18`](../../../../OSS/executorch/tools/wheel/pip_data_bin_init.py.in#L18) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_find_executable_files_under` (L18), `_run` (L35). |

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

**Coverage ledger:** 36 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
