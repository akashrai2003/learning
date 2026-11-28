# Extension / Module

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 20

## Component responsibility

This study unit covers `extension/module` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### Module is the app-facing owner around Program and Method

[`Module`](../../../../OSS/executorch/extension/module/module.h#L51-L180) is a higher-level C++ API for loading a `.pte`, discovering named methods, setting inputs, executing and retrieving outputs. Its implementation ([load path](../../../../OSS/executorch/extension/module/module.cpp#L235-L388), [method/input/output path](../../../../OSS/executorch/extension/module/module.cpp#L543-L787)) chooses file/mmap loading, builds memory managers, delegates method loading to `Program`/`Method`, and converts convenience calls into the runtime's typed EValues. It owns application-facing method state and memory policy; it does not replace the bytecode interpreter.

The key design question is lifetime. A loaded method can retain outputs and planned buffers across calls; input EValues may refer to caller-owned tensor storage; memory planning needs the exact arena sizes for the exported program. Read `make_planned_memory` and the device/shared-arena variants beside `load_method`; then check the device-memory and repeated-call tests. The bundled/`.ptn` modules add verification or hook behavior on top of the same underlying runtime, so compare them only after basic `Module` semantics are clear.

**Trace:** `Module::load` → `Program::load` → `Module::load_method` → set inputs → `execute` → get outputs → unload/destruct. For every tensor pointer, say who allocates it and how long it remains valid. Compare with direct [`Program`/`Method`](runtime-executor.md) use and the Python [bindings](extension-pybindings.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/module/BUCK#L1`](../../../../OSS/executorch/extension/module/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/module/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/module/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/module/bundled_module.cpp#L1`](../../../../OSS/executorch/extension/module/bundled_module.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/module/bundled_module.h#L30`](../../../../OSS/executorch/extension/module/bundled_module.h#L30) | C/C++/CUDA implementation or interface: BundledModule, BundledModule. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BundledModule` (L30), `BundledModule` (L30). |
| [`extension/module/module.cpp#L1`](../../../../OSS/executorch/extension/module/module.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/module/module.h#L35`](../../../../OSS/executorch/extension/module/module.h#L35) | C/C++/CUDA implementation or interface: PtnModule, PtnModule, ExecuTorchJni, ExecuTorchJni, Module, Module. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PtnModule` (L35), `PtnModule` (L35), `ExecuTorchJni` (L45), `ExecuTorchJni` (L45), `Module` (L51), `Module` (L51), `LoadMode` (L56), `Format` (L70). |
| [`extension/module/ptn_module.cpp#L17`](../../../../OSS/executorch/extension/module/ptn_module.cpp#L17) | C/C++/CUDA implementation or interface: PtnHookRegistry. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PtnHookRegistry` (L17). |
| [`extension/module/ptn_module.h#L41`](../../../../OSS/executorch/extension/module/ptn_module.h#L41) | C/C++/CUDA implementation or interface: PtnModule, PtnModule, PtnFileSource, Mode, PtnHooks. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PtnModule` (L41), `PtnModule` (L41), `PtnFileSource` (L77), `Mode` (L78), `PtnHooks` (L90). |
| [`extension/module/targets.bzl#L3`](../../../../OSS/executorch/extension/module/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/module/test/BUCK#L1`](../../../../OSS/executorch/extension/module/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/module/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/module/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/module/test/bundled_module_test.cpp#L15`](../../../../OSS/executorch/extension/module/test/bundled_module_test.cpp#L15) | Test/support file: BundledModuleTest, BundledModuleTest. Read the fixture, assertion and implementation contract together. **Symbols:** `BundledModuleTest` (L15), `BundledModuleTest` (L15). |
| [`extension/module/test/module_device_memory_test.cpp#L40`](../../../../OSS/executorch/extension/module/test/module_device_memory_test.cpp#L40) | Test/support file: ModuleDeviceMemoryTest, ModuleDeviceMemoryTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleDeviceMemoryTest` (L40), `ModuleDeviceMemoryTest` (L40). |
| [`extension/module/test/module_test.cpp#L27`](../../../../OSS/executorch/extension/module/test/module_test.cpp#L27) | Test/support file: ModuleTest, ModuleTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ModuleTest` (L27), `ModuleTest` (L27). |
| [`extension/module/test/ptn_hooks_test.cpp#L31`](../../../../OSS/executorch/extension/module/test/ptn_hooks_test.cpp#L31) | Test/support file: FakePtnModule, FakePtnModule, PtnHooksTest, PtnHooksTest. Read the fixture, assertion and implementation contract together. **Symbols:** `FakePtnModule` (L31), `FakePtnModule` (L31), `PtnHooksTest` (L126), `PtnHooksTest` (L126). |
| [`extension/module/test/ptn_no_hooks_test.cpp#L1`](../../../../OSS/executorch/extension/module/test/ptn_no_hooks_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/module/test/resources/README.md#L1`](../../../../OSS/executorch/extension/module/test/resources/README.md#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/module/test/resources/bundled_program.bpte`](../../../../OSS/executorch/extension/module/test/resources/bundled_program.bpte) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`extension/module/test/resources/gen_bundled_program.py#L15`](../../../../OSS/executorch/extension/module/test/resources/gen_bundled_program.py#L15) | Test/support file: SampleModel, __init__, forward, main. Read the fixture, assertion and implementation contract together. **Symbols:** `SampleModel` (L15), `__init__` (L18), `forward` (L23), `main` (L32). |
| [`extension/module/test/targets.bzl#L8`](../../../../OSS/executorch/extension/module/test/targets.bzl#L8) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L8). |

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

**Coverage ledger:** 20 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
