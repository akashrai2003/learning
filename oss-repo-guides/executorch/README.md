# ExecuTorch repository traversal

This guide follows a PyTorch model from capture to a small target-side runtime: export an `ExportedProgram`, lower it into ExecuTorch's Edge dialect, delegate supported subgraphs to a hardware backend, serialize a `.pte` program, load it in C++/Python/mobile, and execute its operators and delegates. It is pinned to one local checkout so links remain reproducible.

## Snapshot and scope

| Item | Value |
|---|---|
| Local checkout | [`OSS/executorch`](../../../OSS/executorch) |
| Pinned revision | [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) |
| Tracked paths | 11,570 at this commit, assigned once across 474 component guides |
| Working tree | Clean when inspected |
| Main implementation | Python export/compiler tooling, C++ portable runtime, C/C++ kernels, hardware-specific backend/delegate code, and model/application examples |
| Submodules | The tracked tree includes gitlink pins; nested submodule contents are not ExecuTorch-owned tracked paths at this revision. |

Start at the [component index](components/INDEX.md) for the file-to-module assignment. Every page has linked file entries, symbol/heading cues and a reading method. The inventory is evidence of path coverage, not proof that every line of every file was read. Large generated trees, test assets, third-party snapshots, binary data and backend-specific implementations need provenance-aware study when a change reaches them.

Read the repository's [`AGENTS.md`](../../../OSS/executorch/AGENTS.md) before code work. It points to specialized workflows for build, export, profile, ARM and Qualcomm changes; those workflows are deliberately not invoked here. No build or test was run while preparing these guides, and the `OSS/executorch` checkout is not modified.

## The mental model: compiler/export path and execution path

ExecuTorch has two systems connected by the `.pte` program format:

1. **Export and lowering on the host.** Python captures PyTorch behavior, normalizes/validates the graph, converts to the Edge dialect, applies passes, partitions supported regions, calls backend preprocessors to compile delegated segments, plans memory, emits the execution program, and serializes it with constants/delegate data.
2. **Loading and execution on the target.** The C++ runtime validates/loads the program, resolves operators and backend delegates, binds memory and inputs, interprets execution-plan instructions, calls portable kernels or delegates, and returns output values.

The target app generally does not need to import the Python exporter. It needs the runtime and only the operators/backends the exported program uses. A `.pte` is therefore an executable deployment contract: graph metadata, operator names, planned memory, constant data, delegate identifiers/specs and backend-compiled bytes must agree with the runtime build.

```mermaid
flowchart LR
    Model[PyTorch nn.Module] --> Capture[torch.export / ExportedProgram]
    Capture --> Aten[ATen graph + graph signature]
    Aten --> Edge[EXIR passes: Edge dialect]
    Edge --> Part[Partitioner: supported subgraphs]
    Part --> Backend[Backend preprocess: delegate bytes + compile specs]
    Part --> Portable[Remaining portable operators]
    Backend --> Emit[Memory planning + program emission]
    Portable --> Emit
    Emit --> PTE[Serialized .pte]
    PTE --> Loader[C++ Program / Module loader]
    Loader --> Method[Method: values + memory + instruction chains]
    Method --> Kernels[Operator registry / portable kernels]
    Method --> Delegate[BackendInterface / device delegate]
    Kernels --> Out[Outputs]
    Delegate --> Out
```

The diagram is a conceptual route. Some APIs combine steps; some backends compile parts during Python export, others package external constants or runtime-loaded libraries; model examples may serialize multiple named methods/files. Trace the chosen example's actual input and output structures rather than assuming one `.pte` equals one `forward` graph.

## Repository map by responsibility

| Area | What it owns | Begin here |
|---|---|---|
| [`exir/`](../../../OSS/executorch/exir/) | ExportedProgram conversion, Edge dialect, passes, partitioning/lowering, emitter, serialization and verification | [`_program.py`](../../../OSS/executorch/exir/program/_program.py#L1318-L1445), [`backend_api.py`](../../../OSS/executorch/exir/backend/backend_api.py#L46-L120) |
| [`backends/`](../../../OSS/executorch/backends/) | Backend-specific partitioners, quantizers, preprocessors/compiler bindings, runtime delegates and operator implementations | [QNN partitioner](../../../OSS/executorch/backends/qualcomm/partition/qnn_partitioner.py#L249-L330), [QNN preprocess](../../../OSS/executorch/backends/qualcomm/qnn_preprocess.py#L91-L190) |
| [`runtime/`](../../../OSS/executorch/runtime/) | C++ program/method execution, values/tensors, memory, delegate and operator interfaces, platform abstraction | [`Program::load`](../../../OSS/executorch/runtime/executor/program.cpp#L73-L150), [`Method::execute`](../../../OSS/executorch/runtime/executor/method.cpp#L1950-L2015) |
| [`kernels/`](../../../OSS/executorch/kernels/) | Portable, optimized and quantized operator implementations, registration/build support and kernel tests | [`op_add.cpp`](../../../OSS/executorch/kernels/portable/cpu/op_add.cpp#L1-L115), [portable kernel overview](../../../OSS/executorch/kernels/portable/README.md) |
| [`extension/`](../../../OSS/executorch/extension/) | Higher-level C++ Module API, Python bindings, Android/Apple/mobile and LLM runtime integration | [Python bindings](../../../OSS/executorch/extension/pybindings/pybindings.cpp#L1-L90), [LLM runner](../../../OSS/executorch/extension/llm/runner/README.md) |
| [`examples/`](../../../OSS/executorch/examples/) | End-to-end export, runtime and deployment paths for model families and target platforms | [model examples](../../../OSS/executorch/examples/models/), [LLM server](../../../OSS/executorch/examples/llm_server/README.md) |
| [`codegen/`, `schema/`, `tools/`](../../../OSS/executorch/codegen/) | Generated operator metadata, serialized schema, build/codegen utilities and developer tools | [schema](../../../OSS/executorch/schema/), [codegen tools](../../../OSS/executorch/codegen/tools/) |
| `docs/`, `website/`, CI and configuration | User contract, contributor/build workflows, release validation, docs and browser playground | [docs/source](../../../OSS/executorch/docs/source/), [CMake presets](../../../OSS/executorch/CMakePresets.json) |

The component index refines each of these into submodules. In the large `backends/` tree, each delegate has its own graph-support rules, quantization/compiler inputs, runtime ABI and build matrix; compare one backend's export side with the matching runtime side before generalizing.

## End-to-end route A: export, lower, serialize

Use a tiny model first (the root README's add example is a good model). Then follow a real backend example.

1. **Capture a stable graph.** `torch.export.export(model, example_inputs)` records graph operations, input constraints and state. The exported graph is not yet an ExecuTorch deployment artifact. Inspect model code and example inputs beside the exported graph; changing shape assumptions can change guards and specialization.
2. **Convert ATen to Edge.** [`to_edge_transform_and_lower`](../../../OSS/executorch/exir/program/_program.py#L1318-L1445) is the combined route: it builds an Edge program, applies optional transforms, applies partitioners in order, and validates the result. [`to_edge`](../../../OSS/executorch/exir/program/_program.py#L1460-L1538) is the graph conversion route without backend partitioning. The conversion path applies a decomposition table and Edge verification; the fast combined route matters for backends whose custom ops must not be decomposed first.
3. **Partition and preprocess.** A [`Partitioner`](../../../OSS/executorch/exir/backend/partitioner.py#L37-L118) identifies supported regions and returns tags/delegation specs. [`to_backend`](../../../OSS/executorch/exir/backend/backend_api.py#L46-L125) constructs lowered modules; backend [`preprocess`](../../../OSS/executorch/exir/backend/backend_details.py#L99-L160) receives the exported subgraph and compile specs, then returns backend data to embed or externalize. Unsupported operations stay in the portable graph when the partitioner permits that fallback.
4. **Inspect the generated call boundary.** A delegated subgraph becomes a delegate call with an identifier, compile specs and processed bytes. Those bytes are opaque to EXIR after backend preprocess; backend correctness and cache compatibility become the backend's responsibility. Check graph partition tags, node ordering, tensor layouts and the generated delegate metadata.
5. **Lower to execution dialect.** [`EdgeProgramManager.to_executorch`](../../../OSS/executorch/exir/program/_program.py#L1757-L1895) applies execution passes, operator conversion, memory planning and program emission, preserving pass results and method metadata. [`ExecutorchProgramManager`](../../../OSS/executorch/exir/program/_program.py#L1911-L1945) owns one or more lowered methods and the serialization boundary.
6. **Serialize and compare.** The final manager's [`buffer` and `save`](../../../OSS/executorch/exir/program/_program.py#L2040-L2112) produce the `.pte` representation. Run the same inputs through eager PyTorch and the ExecuTorch runtime, compare outputs with an explicit tolerance, and record model/export config, quantization, backend and target.

At each stage, write down the representation (ATen graph, Edge graph, delegate-lowered graph, execution plan, serialized bytes), which invariants are checked, and what state is owned by the manager versus a backend.

## End-to-end route B: load and execute from C++

1. [`Program::load`](../../../OSS/executorch/runtime/executor/program.cpp#L73-L155) reads the extended header/program segment, validates file boundaries and loads FlatBuffer metadata/constant segments through a `DataLoader`. This load is not the same as allocating all tensor storage; weights may live in separate segments or named external data.
2. [`Program::load_method`](../../../OSS/executorch/runtime/executor/program.cpp#L385-L422) selects a named `ExecutionPlan` and calls [`Method::load`](../../../OSS/executorch/runtime/executor/method.cpp#L1013-L1075). Method initialization parses values, allocates method-owned runtime state, resolves kernel registrations and initializes any backend delegates.
3. The method exposes metadata and input/output slots. The caller must set all required input values with compatible shapes/types, provide memory managers/allocators consistent with the exported memory plan, and keep buffers alive as long as the runtime contract requires.
4. [`Method::execute`](../../../OSS/executorch/runtime/executor/method.cpp#L1950-L2015) checks initialization and complete inputs, then walks serialized instruction chains. Operator instructions resolve through the kernel registry; delegate instructions invoke the backend handle created during method load. Outputs are represented as `EValue`s and tensor storage is a view over runtime-managed memory.
5. The higher-level [`Module`](../../../OSS/executorch/extension/module/module.cpp#L1-L120) wraps program/method handling for common applications. Study it after understanding `Program`/`Method`; it is a convenience owner, not the bytecode engine.

The runtime execution contract is resource-oriented. Method memory, planned tensor buffers, temporary scratch, delegate state, external weights and input/output storage can have different allocators and lifetimes. Trace constructor/destructor and error cleanup paths; do not equate a tensor view with ownership of the referenced memory.

## Backend and quantization route: Qualcomm QNN as a concrete example

The Qualcomm backend is a good bridge from graph-level Python to a device runtime:

1. [`QnnPartitioner`](../../../OSS/executorch/backends/qualcomm/partition/qnn_partitioner.py#L249-L360) defines which graph regions and operator patterns can be delegated, how compiler specs are represented, and which nodes remain on the portable path.
2. [`QnnQuantizer`](../../../OSS/executorch/backends/qualcomm/quantizer/quantizer.py#L338-L435) applies a backend-aware quantization policy. Follow its qconfig mapping and module/node predicates into the observer/fake-quant setup; quantization is an export-time graph/data contract, not just an integer dtype flag.
3. [`QnnBackend.preprocess`](../../../OSS/executorch/backends/qualcomm/qnn_preprocess.py#L91-L190) consumes the lowered graph plus compile specs, runs the QNN compiler/exporter path and returns processed delegate data. Inspect what is serialized, what is a runtime dependency, and which SoC/compiler options affect the cache key.
4. The target runtime registers a QNN `BackendInterface`; [`BackendDelegate::Init`](../../../OSS/executorch/runtime/executor/method.cpp#L61-L156) resolves the backend ID, obtains processed data and compile specs, calls `init`, and owns the resulting delegate handle/segment until destruction. Runtime execution calls the delegate interface with EValue arguments.

The export partitioner's supported-operator list, quantizer, compiler preprocess, serialized delegate ID/data, target runtime library and application build must agree. A successful `.pte` build on the host does not prove the target runtime contains the backend or that the selected SoC accepts the compiled graph.

## Python engineering lessons in this codebase

- **Keep capture, transformation and runtime concerns distinct.** Use standard `torch.export` to describe model behavior, EXIR passes to change graph form, partitioners to select backend ownership, and runtime code to execute. Do not hide backend-only assumptions in model `forward` when the backend can own them.
- **Treat graph rewrites as contract-preserving transformations.** A pass must preserve graph signature, state_dict/constant references, range constraints, alias/mutation semantics and verifier invariants. Compare before/after node semantics and keep the smallest pass test.
- **Make backend support explicit.** `is_node_supported`, constraints, compiler specs, quantization policy and fallback determine which graph executes where. Unsupported features should be rejected or left on a known portable path, not silently accepted then miscompiled.
- **Pin shape and dtype assumptions.** Example inputs can drive specialization and memory planning. Add explicit dynamic-shape constraints where the model needs them; record what remains static and what the backend supports.
- **Separate Python-owned from target-owned memory.** FlatBuffers, segment data, external weights and delegate-preprocessed data may be loaded differently. Do not retain a borrowed NumPy/torch buffer past its documented lifetime.
- **Keep convenience APIs typed and observable.** The user-facing extension/runtime should report which method/backend failed and preserve the native error cause. Avoid “catch all and return empty output” behavior across export or Python/C++ boundaries.
- **Write focused tests at the level of the claim.** A pass unit test checks graph rewrite; a backend partition test checks support/fallback; serialization tests check format; runtime C++ tests check method execution; target-device tests check accelerator and deployment behavior. One layer does not prove another.
- **Use current project workflows.** The repository's `AGENTS.md` lists build/export/profile/backend skills and current commands. These guides do not replace those instructions or establish that any target is available.

## C++ runtime and low-level kernel study

### C++ ownership, ABI and runtime interfaces

- [`Program`](../../../OSS/executorch/runtime/executor/program.h#L48-L110) owns access to the serialized program and method metadata. `DataLoader` abstracts byte loading; segments/constants may be inline, mmap-backed or external.
- [`Method`](../../../OSS/executorch/runtime/executor/method.h#L63-L145) owns loaded execution state and references a `MemoryManager`; callers supply inputs and invoke execution. Learn the initialization state machine and how an error leaves the method non-executable.
- [`MemoryManager`](../../../OSS/executorch/runtime/executor/memory_manager.h#L32-L100) combines allocators for method state, planned tensor memory and temporary storage. Allocator choice is part of a target's memory budget and alignment contract.
- [`Tensor`](../../../OSS/executorch/runtime/core/portable_type/tensor.h#L29-L125) stores a non-owning view over typed data plus sizes/strides/dim-order metadata. `EValue` is the runtime's tagged value container for tensors and scalar/container values. Track ownership outside the view object.
- [`BackendInterface`](../../../OSS/executorch/runtime/backend/interface.h#L1-L135) defines delegate initialization, execution and destruction. The backend handle must outlive every call and be torn down before its loaded runtime/library becomes invalid.
- [`operator_registry.h`](../../../OSS/executorch/runtime/kernel/operator_registry.h#L1-L140) resolves serialized operator names to linked kernel functions. Selective build and codegen decide which registrations exist in the binary.

ExecuTorch's C++ style relies on explicit `Result<T>`/`Error`, spans, placement allocation and no-exception-compatible runtime conventions. Understand each object lifetime and allocator before changing containers or returning references. The exported Python API can make a view look like a new tensor even though the backing memory is a separately owned runtime buffer.

### CPU/GPU/accelerator kernels

Start with portable [`op_add.cpp`](../../../OSS/executorch/kernels/portable/cpu/op_add.cpp#L1-L115), then trace its schema/registration/build wiring and nearest numerical test. Move to one optimized implementation (XNNPACK, optimized CPU, Vulkan or CUDA) only after you can state the portable output contract. For every kernel, derive shape/stride/index math, supported dtype/layout, accumulation precision, tails, alignment, scratch and synchronization. Backend delegate kernels may use a vendor compiler/runtime rather than a local CUDA launch; identify which layer compiles and which layer executes them.

The repository has a CUDA backend under [`backends/cuda/`](../../../OSS/executorch/backends/cuda/) and portable/optimized kernels under [`kernels/`](../../../OSS/executorch/kernels/). CUDA support is a target path, not a universal execution guarantee. Trace `torch op → ExecuTorch op/schema → registration → selected kernel/backend → CUDA launch or external library → test/benchmark`. Do not infer that a `.cu` exists or that a host export succeeded as proof that a device, dtype or shape uses that kernel.

## Staged traversal and mastery gates

| Stage | Study | Evidence to write before moving on |
|---|---|---|
| 1. Product and target | Root README, docs quick start, runtime compatibility, one small example | Describe host export versus target runtime, target dependencies and `.pte` compatibility. |
| 2. PyTorch capture | Example model, `torch.export.export`, graph signature and constraints | Draw model inputs/state/output and list static/dynamic shape assumptions. |
| 3. EXIR conversion | `to_edge`, passes, verifiers, Edge program manager | Compare ATen and Edge node graphs; explain one decomposition and its verifier. |
| 4. Backend lowering | Partitioner, backend API/details, QNN or XNNPACK | Mark delegated and portable nodes, compile specs, serialized bytes and fallback. |
| 5. Emission/serialization | Execution passes, memory planning, emitter, FlatBuffers/data serializer | Inspect execution plan, op names, constant segments, delegate references and memory sizes. |
| 6. Runtime execution | Program, Method, EValue/Tensor, memory manager, operator registry | Trace load → set inputs → execute instructions → output → destroy; annotate every owner. |
| 7. Kernels | Portable reference, one optimized CPU/GPU/accelerator path and its test | Derive one tensor's indexing/numeric result and explain dispatch/fallback. |
| 8. Mobile/embedded | Android/iOS/Zephyr/MCU integration for the target of interest | Identify ABI/runtime packaging, toolchain, memory budget and device-level validation. |
| 9. Contribution | Repo guidance, closest unit/runtime/backend tests and CI target | Draft a smallest failing case, ownership boundary and test plan before touching code. |

**Mastery gate:** explain from memory how a Python `ExportedProgram` becomes a delegate/portable execution plan, how a target runtime finds each operator/backend, where planned memory comes from, and what fails when an operator or backend registration is missing. Then choose one component from the [index](components/INDEX.md), read its full implementation and tests, and state one safe contribution-sized change.

## References within this checkout

- [ExecuTorch project overview](../../../OSS/executorch/README.md)
- [Build from source guide](../../../OSS/executorch/docs/source/using-executorch-building-from-source.md)
- [Export and lowering guide](../../../OSS/executorch/docs/source/using-executorch-export.md)
- [Backend overview](../../../OSS/executorch/docs/source/backends-overview.md)
- [Kernel library guide](../../../OSS/executorch/docs/source/kernel-library-selective-build.md)
- [Runtime compatibility policy](../../../OSS/executorch/runtime/COMPATIBILITY.md)
- [C++ Module implementation](../../../OSS/executorch/extension/module/module.cpp)
- [Component index](components/INDEX.md)
