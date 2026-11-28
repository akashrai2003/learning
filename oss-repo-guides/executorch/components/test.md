# Test

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 38

## Component responsibility

This study unit covers `test` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`test/.gitignore#L1`](../../../../OSS/executorch/test/.gitignore#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/BUCK#L1`](../../../../OSS/executorch/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/CMakeLists.txt#L1`](../../../../OSS/executorch/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/__init__.py`](../../../../OSS/executorch/test/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`test/bloaty/executorch.bloaty#L1`](../../../../OSS/executorch/test/bloaty/executorch.bloaty#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/build_optimized_size_test.sh#L1`](../../../../OSS/executorch/test/build_optimized_size_test.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/build_size_test.sh#L1`](../../../../OSS/executorch/test/build_size_test.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/end2end/BUCK#L1`](../../../../OSS/executorch/test/end2end/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/end2end/__init__.py`](../../../../OSS/executorch/test/end2end/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`test/end2end/exported_module.py#L32`](../../../../OSS/executorch/test/end2end/exported_module.py#L32) | Test/support file: ExportedModule, __init__, get_random_inputs, export, get_inputs_adapter. Read the fixture, assertion and implementation contract together. **Symbols:** `ExportedModule` (L32), `__init__` (L43), `get_random_inputs` (L60), `export` (L65), `get_inputs_adapter` (L87), `return_wrapper` (L114). |
| [`test/end2end/register_scratch_meta_fns.py#L29`](../../../../OSS/executorch/test/end2end/register_scratch_meta_fns.py#L29) | Test/support file: linear_out_get_scratch_metas. Read the fixture, assertion and implementation contract together. **Symbols:** `linear_out_get_scratch_metas` (L29). |
| [`test/end2end/targets.bzl#L4`](../../../../OSS/executorch/test/end2end/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |
| [`test/end2end/test_end2end.py#L83`](../../../../OSS/executorch/test/end2end/test_end2end.py#L83) | Test/support file: ModuleBasic, __init__, forward, get_random_inputs, ModuleOpsReturnMulti. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleBasic` (L83), `__init__` (L84), `forward` (L87), `get_random_inputs` (L90), `ModuleOpsReturnMulti` (L94), `__init__` (L95), `forward` (L98), `get_random_inputs` (L102). |
| [`test/end2end/test_temp_allocator_fix.py#L21`](../../../../OSS/executorch/test/end2end/test_temp_allocator_fix.py#L21) | Test/support file: TopKModel, __init__, forward, TopKModelWithOut, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `TopKModel` (L21), `__init__` (L24), `forward` (L28), `TopKModelWithOut` (L34), `__init__` (L37), `forward` (L41), `test_topk_without_out_parameter` (L48), `test_topk_with_out_parameter` (L95). |
| [`test/models/BUCK#L1`](../../../../OSS/executorch/test/models/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/models/__init__.py`](../../../../OSS/executorch/test/models/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`test/models/deprecated/BUCK#L1`](../../../../OSS/executorch/test/models/deprecated/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/models/deprecated/ModuleLinear-no-constant-segment.pte`](../../../../OSS/executorch/test/models/deprecated/ModuleLinear-no-constant-segment.pte) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`test/models/deprecated/README.md#L1`](../../../../OSS/executorch/test/models/deprecated/README.md#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/models/export_delegated_program.py#L55`](../../../../OSS/executorch/test/models/export_delegated_program.py#L55) | Test/support file: ModuleAddMul, __init__, forward, get_random_inputs, ModuleAddLarge. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleAddMul` (L55), `__init__` (L56), `forward` (L59), `get_random_inputs` (L66), `ModuleAddLarge` (L70), `__init__` (L71), `forward` (L74), `get_random_inputs` (L82). |
| [`test/models/export_program.py#L36`](../../../../OSS/executorch/test/models/export_program.py#L36) | Test/support file: ModuleBasic, __init__, forward, get_random_inputs, get_export_kwargs. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleBasic` (L36), `__init__` (L37), `forward` (L40), `get_random_inputs` (L43), `get_export_kwargs` (L47), `ModuleIndex` (L55), `__init__` (L56), `forward` (L59). |
| [`test/models/export_program_with_device_info.py#L30`](../../../../OSS/executorch/test/models/export_program_with_device_info.py#L30) | Test/support file: ModuleAddWithDevice, forward, get_random_inputs, ModuleAddConstantWithDevice, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleAddWithDevice` (L30), `forward` (L33), `get_random_inputs` (L36), `ModuleAddConstantWithDevice` (L40), `__init__` (L45), `forward` (L49), `get_random_inputs` (L52), `export_constant_on_device` (L56). |
| [`test/models/generate_linear_out_bundled_program.py#L34`](../../../../OSS/executorch/test/models/generate_linear_out_bundled_program.py#L34) | Test/support file: main. Read the fixture, assertion and implementation contract together. **Symbols:** `main` (L34). |
| [`test/models/linear_model.py#L10`](../../../../OSS/executorch/test/models/linear_model.py#L10) | Test/support file: LinearModel, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `LinearModel` (L10), `__init__` (L11), `forward` (L16). |
| [`test/models/targets.bzl#L3`](../../../../OSS/executorch/test/models/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`test/run_oss_cpp_tests.sh#L1`](../../../../OSS/executorch/test/run_oss_cpp_tests.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/size_test.cpp#L1`](../../../../OSS/executorch/test/size_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/targets.bzl#L12`](../../../../OSS/executorch/test/targets.bzl#L12) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L12). |
| [`test/utils/BUCK#L1`](../../../../OSS/executorch/test/utils/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/CMakeLists.txt#L1`](../../../../OSS/executorch/test/utils/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/DeathTest.h#L1`](../../../../OSS/executorch/test/utils/DeathTest.h#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/OSSTest.cmake.in#L1`](../../../../OSS/executorch/test/utils/OSSTest.cmake.in#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/OSSTestConfig.json#L1`](../../../../OSS/executorch/test/utils/OSSTestConfig.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/UnitTestMain.cpp#L1`](../../../../OSS/executorch/test/utils/UnitTestMain.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/alignment.h#L1`](../../../../OSS/executorch/test/utils/alignment.h#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/alignment_test.cpp#L1`](../../../../OSS/executorch/test/utils/alignment_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`test/utils/generate_gtest_cmakelists.py#L14`](../../../../OSS/executorch/test/utils/generate_gtest_cmakelists.py#L14) | Test/support file: calculate_project_name, calculate_relative_path, format_template, write_template, read_config_json. Read the fixture, assertion and implementation contract together. **Symbols:** `calculate_project_name` (L14), `calculate_relative_path` (L23), `format_template` (L32), `write_template` (L46), `read_config_json` (L54). |
| [`test/utils/targets.bzl#L3`](../../../../OSS/executorch/test/utils/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |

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

**Coverage ledger:** 38 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
