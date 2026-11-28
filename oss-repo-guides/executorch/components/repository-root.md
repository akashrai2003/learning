# Repository Root

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 45

## Component responsibility

This study unit covers `repository root` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`.bandit.yaml#L1`](../../../../OSS/executorch/.bandit.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`.buckconfig#L1`](../../../../OSS/executorch/.buckconfig#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.clang-format#L1`](../../../../OSS/executorch/.clang-format#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.clang-tidy#L1`](../../../../OSS/executorch/.clang-tidy#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.cmake-format.yaml#L1`](../../../../OSS/executorch/.cmake-format.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`.cmakelintrc#L1`](../../../../OSS/executorch/.cmakelintrc#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.flake8#L1`](../../../../OSS/executorch/.flake8#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.gitattributes#L1`](../../../../OSS/executorch/.gitattributes#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.gitignore#L1`](../../../../OSS/executorch/.gitignore#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.gitmodules#L1`](../../../../OSS/executorch/.gitmodules#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`.lintrunner.toml#L1`](../../../../OSS/executorch/.lintrunner.toml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`.mypy.ini#L1`](../../../../OSS/executorch/.mypy.ini#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`AGENTS.md#L1`](../../../../OSS/executorch/AGENTS.md#L1) | - `/setup` - Set up environment |
| [`BUCK#L1`](../../../../OSS/executorch/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`CLAUDE.md#L1`](../../../../OSS/executorch/CLAUDE.md#L1) | - `/setup` - Set up environment |
| [`CMakeLists.txt#L1`](../../../../OSS/executorch/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`CMakePresets.json#L1`](../../../../OSS/executorch/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`CODEOWNERS#L1`](../../../../OSS/executorch/CODEOWNERS#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`CODE_OF_CONDUCT.md#L1`](../../../../OSS/executorch/CODE_OF_CONDUCT.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`CONTRIBUTING.md#L1`](../../../../OSS/executorch/CONTRIBUTING.md#L1) | For Android, please refer to the [Android documentation](docs/source/using-executorch-android.md). |
| [`LICENSE#L1`](../../../../OSS/executorch/LICENSE#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`Makefile#L1`](../../../../OSS/executorch/Makefile#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`Package.swift#L1`](../../../../OSS/executorch/Package.swift#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`README-wheel.md#L1`](../../../../OSS/executorch/README-wheel.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`README.md#L134`](../../../../OSS/executorch/README.md#L134) | Documentation contract or workflow; connect its guidance to the implementation, example and test. **Symbols:** `Add` (L134), `forward` (L135). |
| [`Test.cmake#L1`](../../../../OSS/executorch/Test.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`conftest.py#L41`](../../../../OSS/executorch/conftest.py#L41) | Why PyTorch's test-run reporter cannot run in this CI job, or None. **Symbols:** `_torchci_preflight` (L41), `_torchci_warn` (L63), `pytest_configure` (L77), `pytest_runtest_setup` (L100). |
| [`install_executorch.bat#L1`](../../../../OSS/executorch/install_executorch.bat#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`install_executorch.py#L32`](../../../../OSS/executorch/install_executorch.py#L32) | Change the current directory to new_dir and yield. When exiting the context, change back to the original directory. **Symbols:** `pushd` (L32), `clean` (L42), `get_required_submodule_paths` (L111), `check_and_update_submodules` (L132), `check_folder` (L133), `_parse_args` (L165), `main` (L215). |
| [`install_executorch.sh#L1`](../../../../OSS/executorch/install_executorch.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`install_requirements.py#L44`](../../../../OSS/executorch/install_requirements.py#L44) | Python module: torchao_from_source, get_torchao_version, get_torch_url, install_requirements, install_optional_example_requirements, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `torchao_from_source` (L44), `get_torchao_version` (L51), `get_torch_url` (L61), `install_requirements` (L83), `install_optional_example_requirements` (L191), `main` (L236). |
| [`install_requirements.sh#L1`](../../../../OSS/executorch/install_requirements.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`install_utils.py#L27`](../../../../OSS/executorch/install_utils.py#L27) | Bootstrap pip with uv when it is missing from the running Python. **Symbols:** `ensure_pip` (L27), `is_cmake_option_on` (L46), `is_cuda_available` (L66), `is_vulkan_available` (L80), `UnsupportedCudaVersionError` (L118), `__init__` (L119), `_get_cuda_version` (L125), `_selected_nvcc` (L174). |
| [`pyproject.toml#L1`](../../../../OSS/executorch/pyproject.toml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`pytest-windows.ini#L1`](../../../../OSS/executorch/pytest-windows.ini#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`pytest.ini#L1`](../../../../OSS/executorch/pytest.ini#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`repro_mypy_ci.sh#L1`](../../../../OSS/executorch/repro_mypy_ci.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`requirements-dev.txt#L1`](../../../../OSS/executorch/requirements-dev.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`requirements-examples.txt#L1`](../../../../OSS/executorch/requirements-examples.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`requirements-lintrunner.txt#L1`](../../../../OSS/executorch/requirements-lintrunner.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`run_python_script.sh#L1`](../../../../OSS/executorch/run_python_script.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`setup.py#L130`](../../../../OSS/executorch/setup.py#L130) | Source-tree prefixes holding code from another repository. **Symbols:** `_is_macos` (L130), `_is_windows` (L134), `_is_env_flag_enabled` (L138), `_is_minimal_build` (L142), `_minimal_cmake_flags` (L146), `_vendored_prefixes` (L190), `_is_vendored_path` (L263), `_minimal_packages` (L283). |
| [`shim`](../../../../OSS/executorch/shim) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`torch_pin.py#L1`](../../../../OSS/executorch/torch_pin.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`version.txt#L1`](../../../../OSS/executorch/version.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 45 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
