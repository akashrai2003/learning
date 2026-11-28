# Extension / Wasm

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 19

## Component responsibility

This study unit covers `extension/wasm` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/wasm/BUCK#L1`](../../../../OSS/executorch/extension/wasm/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/wasm/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/wasm/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/wasm/README.md#L1`](../../../../OSS/executorch/extension/wasm/README.md#L1) | git clone https://github.com/emscripten-core/emsdk.git |
| [`extension/wasm/test/.gitignore#L1`](../../../../OSS/executorch/extension/wasm/test/.gitignore#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/BUCK#L1`](../../../../OSS/executorch/extension/wasm/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/wasm/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/package.json#L1`](../../../../OSS/executorch/extension/wasm/test/package.json#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/test_model.py#L8`](../../../../OSS/executorch/extension/wasm/test/test_model.py#L8) | Test/support file: IndexModel, forward, AddAllModel, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `IndexModel` (L8), `forward` (L9), `AddAllModel` (L13), `forward` (L14). |
| [`extension/wasm/test/test_models/README.md#L1`](../../../../OSS/executorch/extension/wasm/test/test_models/README.md#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/test_webgpu_configuration.py#L20`](../../../../OSS/executorch/extension/wasm/test/test_webgpu_configuration.py#L20) | Test/support file: _guarded_blocks, _read, _read_root, TestWebGPUWasmOption, test_block_parser_finds_every_block_and_skips_nested_endif. Read the fixture, assertion and implementation contract together. **Symbols:** `_guarded_blocks` (L20), `_read` (L54), `_read_root` (L58), `TestWebGPUWasmOption` (L67), `test_block_parser_finds_every_block_and_skips_nested_endif` (L68), `test_option_defaults_off_and_requires_wasm_and_webgpu` (L89), `test_backend_is_added_before_the_wasm_extension` (L102), `test_webgpu_build_runs_configuration_contract_tests` (L113). |
| [`extension/wasm/test/unittests.js#L1`](../../../../OSS/executorch/extension/wasm/test/unittests.js#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/unittests_etdump.js#L1`](../../../../OSS/executorch/extension/wasm/test/unittests_etdump.js#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/unittests_etdump_disabled.js#L1`](../../../../OSS/executorch/extension/wasm/test/unittests_etdump_disabled.js#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/xplat_build.sh#L1`](../../../../OSS/executorch/extension/wasm/test/xplat_build.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/test/yarn.lock#L1`](../../../../OSS/executorch/extension/wasm/test/yarn.lock#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/wasm/tokenizers/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/wasm/tokenizers/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/wasm/tokenizers/README.md#L1`](../../../../OSS/executorch/extension/wasm/tokenizers/README.md#L1) | emcmake cmake . -DEXECUTORCH_BUILD_TOKENIZERS_WASM=ON \ |
| [`extension/wasm/tokenizers/tokenizers.cpp#L69`](../../../../OSS/executorch/extension/wasm/tokenizers/tokenizers.cpp#L69) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L69), `ET_EXPERIMENTAL` (L69). |
| [`extension/wasm/wasm_bindings.cpp#L151`](../../../../OSS/executorch/extension/wasm/wasm_bindings.cpp#L151) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L151), `ET_EXPERIMENTAL` (L151), `ET_EXPERIMENTAL` (L411), `ET_EXPERIMENTAL` (L433), `ET_EXPERIMENTAL` (L499), `ET_EXPERIMENTAL` (L499), `ET_EXPERIMENTAL` (L527), `ET_EXPERIMENTAL` (L527). |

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

**Coverage ledger:** 19 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
