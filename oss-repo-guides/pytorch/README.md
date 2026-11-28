# PyTorch repository map and traversal guide

> **Snapshot:** [`pytorch` at `ec57b6910b07c180a33fc6ad614effe5e9772ffd`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · 22,407 Git-tracked paths · approximately 253.3 MB of tracked file content. The checkout was clean when this guide was prepared. All GitHub links below are pinned to this commit; relative links open the matching local checkout under `Desktop/OSS/pytorch`.

This guide is a route through PyTorch from Python API calls down through code generation, dispatch, native kernels, autograd, compiler/export, and distributed execution. It is paired with component guides that assign every tracked path to an exact file-level ledger. These maps do **not** mean every line in every tracked file was read or analyzed. The deep route prioritizes architecture boundaries and representative end-to-end paths; use the component ledgers to continue through each file.

For the cross-repository overview, see [the local OSS source map](../../OSS_SOURCE_MAP.md). Do not edit this clone while studying. The PyTorch repository's own [`AGENTS.md`](../../../OSS/pytorch/AGENTS.md) asks contributors to read [`AI_POLICY.md`](../../../OSS/pytorch/AI_POLICY.md), use the repo's documented build/test workflows, edit `.pyi.in` templates rather than generated stubs, and avoid autonomous GitHub actions. [`torch/distributed/AGENTS.md`](../../../OSS/pytorch/torch/distributed/AGENTS.md) adds distributed-specific design and test constraints.

## How to use the guide

1. Follow the phases in order once. Keep a notebook with the public contract, state owner, important invariant, and next call/helper for each boundary.
2. For each link, inspect the full function plus its callers and tests. Reproduce a tiny CPU example before adding device, dtype, shape, aliasing, or concurrency complexity.
3. Keep three maps separate: **schema/codegen**, **runtime dispatch**, and **kernel implementation**. Similar names across these layers do not mean they are the same function.
4. Use each component guide ledger to mark files as you personally traverse them. Start with handwritten sources, tests and docs; then generated inputs, backend-specific implementations, vendor integration and fixtures.
5. Treat behavior as a contract across devices and releases. A locally passing CPU case cannot establish CUDA, ROCm, MPS, XPU, sparse, autograd, export or ABI behavior.

## The repository in one mental model

PyTorch is a Python-first tensor framework backed by C++ libraries. The public Python API is not a thin wrapper over one monolithic C++ program: Python owns much of the module, optimizer, data, compiler orchestration and user-facing behavior, while the native stack owns storage/tensor primitives, operator schemas, dispatch and device execution.

```mermaid
flowchart TD
  User[Python user code] --> Frontend[torch Python API and nn.Module]
  Frontend --> Binding[torch._C CPython extension]
  Binding --> Schema[ATen operator schema and generated wrappers]
  Schema --> Dispatcher[c10 Dispatcher and DispatchKeySet]
  Dispatcher --> AD[Autograd / functionalization / autocast layers]
  AD --> CPU[ATen CPU implementation]
  AD --> CUDA[ATen CUDA implementation and libraries]
  AD --> Other[Other backends: MPS, XPU, Meta, sparse, quantized]
  CPU --> Alloc[TensorImpl, Storage, allocator, streams/devices]
  CUDA --> Alloc
  Schema --> Codegen[torchgen + tools/autograd generate C++/Python]
  Frontend --> Compiler[torch.compile: Dynamo -> AOTAutograd -> Inductor]
  Frontend --> Export[torch.export -> ExportedProgram]
  Frontend --> Dist[torch.distributed / DDP / ProcessGroup]
```

The arrows are a study model, not a single mandatory call stack. Dispatch keys can add wrappers, composite kernels can implement behavior above a backend, and some operations route to external libraries. Always check the actual schema, dispatch table, selected backend and build flags for the operator you are tracing.

## Coverage inventory at this snapshot

The checkout has 22,407 tracked files, about 253.3 MB in total. The largest language/file groups include `.py` 4,957, `.h` 2,477, `.cpp` 2,296, `.md` 531, `.cu` 365, `.txt` 309, `.yml` 203, `.c` 194, `.sh` 173, `.mm` 131, `.glsl` 116, `[no extension]` 110. Top-level family counts:

| Path family | Tracked files | What to learn there |
|---|---:|---|
| Root configuration and docs | 53 | Build/package metadata, policies, release docs, developer entry points and project configuration. |
| [`.agents/`](../../../OSS/pytorch/.agents/) | 32 | Repository-local assistant/task metadata; tracked as part of this repo, distinct from the excluded sibling Agent-Reach repo. |
| [`.ci/`](../../../OSS/pytorch/.ci/) | 216 | CI orchestration, test/build environment configuration and Docker definitions. |
| [`.github/`](../../../OSS/pytorch/.github/) | 340 | Workflows, templates, automation and repository metadata. |
| [`.devcontainer/`](../../../OSS/pytorch/.devcontainer/) | 7 | Development container setup. |
| [`.claude/`](../../../OSS/pytorch/.claude/) | 2 | Repo-local development metadata. |
| [`android/`](../../../OSS/pytorch/android/) | 93 | Android bindings, build and platform integration. |
| [`aten/`](../../../OSS/pytorch/aten/) | 2,841 | ATen tensor library: schemas, core, native CPU/GPU operations and backend integrations. |
| [`benchmarks/`](../../../OSS/pytorch/benchmarks/) | 545 | Performance and operator benchmark programs; study workload definitions before interpreting results. |
| [`binaries/`](../../../OSS/pytorch/binaries/) | 12 | Small checked-in binary test/support artifacts; not source code to read as text. |
| [`c10/`](../../../OSS/pytorch/c10/) | 447 | Low-level types, devices, dispatch-key sets, errors, guards, intrusive ownership and platform support. |
| [`caffe2/`](../../../OSS/pytorch/caffe2/) | 49 | Compatibility/legacy Caffe2 implementation and integration surface. |
| [`cmake/`](../../../OSS/pytorch/cmake/) | 83 | Build configuration and forwarded platform/build options. |
| [`docs/`](../../../OSS/pytorch/docs/) | 430 | User and contributor documentation, architecture notes and API docs. |
| [`functorch/`](../../../OSS/pytorch/functorch/) | 83 | Transform/functionality sources integrated into modern PyTorch transforms. |
| [`mypy_plugins/`](../../../OSS/pytorch/mypy_plugins/) | 2 | Typing support and static-analysis integration. |
| [`scripts/`](../../../OSS/pytorch/scripts/) | 93 | Developer, build, test, release and maintenance commands. |
| [`test/`](../../../OSS/pytorch/test/) | 11,455 | Unit/integration tests, C++ tests, fixtures, golden/expect files and device-specific coverage. |
| [`third_party/`](../../../OSS/pytorch/third_party/) | 80 | Third-party notices, patches, declarations and vendor integration metadata; inspect provenance/license before treating it as PyTorch-owned code. |
| [`tools/`](../../../OSS/pytorch/tools/) | 436 | Code generation, autograd/codegen, profiling, debugging and maintainer utilities. |
| [`torch/`](../../../OSS/pytorch/torch/) | 5,015 | Python package, compiler/export/distributed frontends, plus `torch/csrc` native Python bindings and C++ API. |
| [`torchgen/`](../../../OSS/pytorch/torchgen/) | 89 | Operator metadata parsing and generation for schemas, wrappers, dispatch and declarations. |

These totals are a snapshot, not a promise that the tree is static. The complete `git ls-files` path inventory is split across the 102 expandable component ledgers linked below; together they form a disjoint file-by-file partition. Tests dominate the file count; many are fixtures or generated expectations rather than implementation. Binary artifacts cannot be meaningfully understood as prose; identify their test owner and format instead. Generated code is often created in the build tree and is deliberately absent from the tracked path list.

<a id="phase-0"></a>

## Phase 0 — Orient and follow repository policy

Read [`README.md`](../../../OSS/pytorch/README.md), [`CONTRIBUTING.md`](../../../OSS/pytorch/CONTRIBUTING.md), [`GLOSSARY.md`](../../../OSS/pytorch/GLOSSARY.md), [`RELEASE.md`](../../../OSS/pytorch/RELEASE.md), [`AGENTS.md`](../../../OSS/pytorch/AGENTS.md), and [`AI_POLICY.md`](../../../OSS/pytorch/AI_POLICY.md). Use the codebase-structure section of CONTRIBUTING as the first directory map. Then read the architecture README files for [`aten/src`](../../../OSS/pytorch/aten/src/README.md), [`torch/csrc`](../../../OSS/pytorch/torch/csrc/README.md), and [autograd](../../../OSS/pytorch/torch/csrc/autograd/README.md).

Before proposing a contribution:

- Find the subsystem owner and existing tests; inspect `CODEOWNERS`, nearby test organization, and current release branch policy.
- Write a minimal behavior statement and reproducer, then trace which layer owns that behavior. PyTorch's AI policy requires meaningful human understanding/review and disclosure for AI-generated material in public issues or PRs. Do not autonomously file, edit, comment on, or reply to GitHub issues/PRs.
- Do not edit generated output when a source schema or template exists. In particular, `.pyi` files generated from `.pyi.in` templates must be changed at the template.
- Use current repo instructions at the time of a real build or test. Commands in this guide explain the workflow; no build or test was run in preparing this guide.

<a id="phase-1"></a>

## Phase 1 — Python import and the native extension boundary

Begin at [`torch/__init__.py`](../../../OSS/pytorch/torch/__init__.py). It defines the package surface, imports the compiled `torch._C` extension and initializes Python/native state. The import is intentionally process-global and cannot be safely replayed; follow the sentinel and extension initialization before trying to simplify import order. The compiled module is assembled in [`torch/csrc/Module.cpp`](../../../OSS/pytorch/torch/csrc/Module.cpp), where the module init path registers Tensor, autograd, device and backend APIs. The bridge has explicit GIL and exception rules; read [`torch/csrc/README.md`](../../../OSS/pytorch/torch/csrc/README.md) before crossing from a C++ function to Python objects.

Key reading slices:

- [Python imports from torch._C](../../../OSS/pytorch/torch/__init__.py#L500-L526) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/__init__.py#L500-L526)
- [extension initialization guard](../../../OSS/pytorch/torch/__init__.py#L1437-L1468) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/__init__.py#L1437-L1468)
- [native extension initialization and generated functions](../../../OSS/pytorch/torch/__init__.py#L2618-L2649) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/__init__.py#L2618-L2649)
- [compiled _C module construction](../../../OSS/pytorch/torch/csrc/Module.cpp#L2513-L2645) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/Module.cpp#L2513-L2645)
- [binding errors, GIL and object rules](../../../OSS/pytorch/torch/csrc/README.md#L39-L117) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/README.md#L39-L117)

**What to learn:** the public namespace combines handwritten Python, generated operator functions and C++-registered objects. Import-time side effects affect extension registration, global dispatch state, multiprocessing setup and Python module identity. A Python stack frame may enter generated CPython bindings before reaching a handwritten C++ call.

<a id="phase-2"></a>

## Phase 2 — Tensor values, metadata, storage and `nn.Module`

A Tensor is not a flat array. Learn the distinction between a Python Tensor wrapper, C++ `Tensor`/`TensorBase`, `TensorImpl`, storage, sizes, strides, dtype, device and dispatch metadata. A view can share storage while changing shape/strides; a copy allocates new storage. Device and layout metadata influence dispatch.

- [Python Tensor wrapper and protocol boundary](../../../OSS/pytorch/torch/_tensor.py#L95-L175) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_tensor.py#L95-L175)
- [C++ Tensor handle](../../../OSS/pytorch/aten/src/ATen/core/TensorBase.h#L38-L112) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/TensorBase.h#L38-L112)
- [TensorImpl metadata and ownership](../../../OSS/pytorch/c10/core/TensorImpl.h#L250-L325) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/core/TensorImpl.h#L250-L325)
- [storage allocation owner](../../../OSS/pytorch/c10/core/StorageImpl.h#L35-L100) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/core/StorageImpl.h#L35-L100)
- [Module state and parameter registration](../../../OSS/pytorch/torch/nn/modules/module.py#L407-L491) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/module.py#L407-L491)
- [Module call path and hook wrapping](../../../OSS/pytorch/torch/nn/modules/module.py#L1792-L1838) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/module.py#L1792-L1838)
- [state_dict surface](../../../OSS/pytorch/torch/nn/modules/module.py#L2186-L2250) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/module.py#L2186-L2250)

`nn.Module.__call__` is framework machinery around `forward`: hooks, pre-hooks, tracing and state can change call behavior. `Module` registration of parameters/buffers and recursive state traversal are part of serialization and distributed behavior. Trace a simple `Linear` call and its parameter state before reading large model implementations.

**Exercise:** create a non-contiguous view, record sizes/strides/storage identity, then predict whether a downstream op can consume it without copying. Compare the answer with the operator's TensorIterator/BLAS path and tests.

<a id="phase-3"></a>

## Phase 3 — Operator schema, code generation and dispatcher

Use matrix multiply `mm` as a concrete vertical slice. The YAML schema is the source of truth for the operator contract and backend registrations; the generator emits wrappers/declarations, and the runtime dispatcher selects a kernel from the input dispatch-key set. A normal user generally calls a generated function such as `torch.mm`; there is no one handwritten Python implementation for each ATen operator.

- [mm schema and CPU/CUDA registrations](../../../OSS/pytorch/aten/src/ATen/native/native_functions.yaml#L4139-L4156) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/native_functions.yaml#L4139-L4156)
- [torchgen command entry](../../../OSS/pytorch/torchgen/gen.py#L2878-L2945) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torchgen/gen.py#L2878-L2945)
- [generated source/header orchestration](../../../OSS/pytorch/torchgen/gen.py#L2344-L2428) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torchgen/gen.py#L2344-L2428)
- [dispatcher registry and lookup API](../../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.h#L72-L205) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/dispatch/Dispatcher.h#L72-L205)
- [unboxed dispatch call](../../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.h#L780-L825) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/dispatch/Dispatcher.h#L780-L825)
- [dispatch-key taxonomy](../../../OSS/pytorch/c10/core/DispatchKey.h#L136-L190) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/core/DispatchKey.h#L136-L190)
- [key-set representation and ordering](../../../OSS/pytorch/c10/core/DispatchKeySet.h#L50-L125) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/core/DispatchKeySet.h#L50-L125)
- [Python custom operator library](../../../OSS/pytorch/torch/library.py#L212-L301) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/library.py#L212-L301)
- [implementation registration](../../../OSS/pytorch/torch/library.py#L442-L520) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/library.py#L442-L520)
- [custom_op authoring API](../../../OSS/pytorch/torch/_library/custom_ops.py#L41-L113) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_library/custom_ops.py#L41-L113)

The dispatcher is a registry of operator schemas and kernels, not an `if device == cuda` statement buried in Python. Dispatch keys represent both backend and behavior layers (autograd, autocast, functionalization, batching, tracing and others); ordering/wrapping matters. `TORCH_LIBRARY` and Python `torch.library` let extensions define a schema, register implementations and, where needed, fake/meta behavior for tracing/compilation. Treat schema, alias/mutation annotations, optional arguments, tags and backend registrations as one contract.

**Exercise:** locate `mm` in YAML, write the exact rank/shape constraints, then follow the generated call name into the dispatcher and selected backend. Compare `mm`, `mm.out` and sparse dispatch rows; note how schema alias annotations constrain mutation and outputs.

<a id="phase-4"></a>

## Phase 4 — CPU and CUDA kernel layers

For matrix multiplication, the meta function checks matrix shapes and allocates output metadata; the CPU implementation calls the CPU addmm path; the CUDA implementation selects a CUDA BLAS path according to device, dtype, layout, sizes and backend availability. This demonstrates that a named ATen operation can reuse a more general implementation.

- [mm meta function](../../../OSS/pytorch/aten/src/ATen/native/LinearAlgebra.cpp#L195-L210) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/LinearAlgebra.cpp#L195-L210)
- [CPU mm implementation](../../../OSS/pytorch/aten/src/ATen/native/LinearAlgebra.cpp#L1622-L1631) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/LinearAlgebra.cpp#L1622-L1631)
- [CUDA addmm backend selection and execution](../../../OSS/pytorch/aten/src/ATen/native/cuda/Blas.cpp#L556-L620) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/Blas.cpp#L556-L620)
- [structured CUDA mm entry](../../../OSS/pytorch/aten/src/ATen/native/cuda/Blas.cpp#L913-L930) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/Blas.cpp#L913-L930)
- [TensorIterator contract and use](../../../OSS/pytorch/aten/src/ATen/TensorIterator.h#L25-L60) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/TensorIterator.h#L25-L60)
- [TensorIteratorConfig construction](../../../OSS/pytorch/aten/src/ATen/TensorIterator.h#L779-L835) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/TensorIterator.h#L779-L835)
- [small CUDA elementwise kernel example](../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryOpsKernel.cu#L20-L78) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/UnaryOpsKernel.cu#L20-L78)
- [generic CUDA elementwise loop machinery](../../../OSS/pytorch/aten/src/ATen/native/cuda/Loops.cuh#L35-L112) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/Loops.cuh#L35-L112)
- [CPU capability/backend dispatch stub](../../../OSS/pytorch/aten/src/ATen/native/DispatchStub.h#L35-L115) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/DispatchStub.h#L35-L115)
- [CUDA stream value and device identity](../../../OSS/pytorch/c10/cuda/CUDAStream.h#L40-L90) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/cuda/CUDAStream.h#L40-L90)
- [RAII device and stream guards](../../../OSS/pytorch/c10/cuda/CUDAGuard.h#L135-L174) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/cuda/CUDAGuard.h#L135-L174)
- [stream-aware allocator lifetime contract](../../../OSS/pytorch/c10/cuda/CUDACachingAllocator.cpp#L125-L152) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/cuda/CUDACachingAllocator.cpp#L125-L152)

### C++ systems habits to practice

- Follow ownership before following arithmetic: who owns the `TensorImpl`, storage and output; is the handle ref-counted; is a reference valid across a stream or callback? Prefer RAII and explicit state over raw owning pointers or hidden dynamic state.
- Read `TORCH_CHECK`/`TORCH_INTERNAL_ASSERT` and shape/dtype/device checks before the fast path. User-caused invalid inputs need actionable public errors; internal invariants should be stated precisely.
- Track CPU scalar dispatch and vectorization separately. CPU capability translation units and `DispatchStub` can select a different implementation for AVX/NEON/etc.; a baseline result does not prove the vector path was exercised.
- Track aliasing and mutation. An `out=` kernel may be given aliased storage; output resizing and overlap rules are often handled by meta functions/TensorIterator before a loop begins.
- Learn C++ template dispatch through one kernel: `AT_DISPATCH_*` binds `scalar_t`; `opmath_type` can accumulate half/bfloat16 in a wider type; macros can hide instantiation and make debugging confusing.

### CUDA engineering habits to practice

- Start with TensorIterator kernels because they teach broadcast, strides, dtype promotion, output layout and indexing. Understand its 32-bit indexing split and offset calculators before writing raw `blockIdx` arithmetic.
- Separate host dispatch from device code. Check the dispatch registration, dtype switch, launch configuration, lambda/device annotations and error checks as distinct stages.
- Make stream/device ownership explicit with guards. CUDA work is asynchronous; an allocation used on another stream needs correct lifetime tracking. Avoid accidental host synchronization in hot paths and understand `recordStream` before changing allocator interactions.
- For a custom kernel, document input/output strides, alignment, tail handling, accumulation dtype, numerical error and launch shapes. Test boundary sizes, empty tensors, non-contiguous inputs, multiple dtypes and device support, not only a large contiguous FP32 case.
- Measure only after warm-up; synchronize at benchmark boundaries; separate compilation/autotuning from steady-state execution. Compare effective bandwidth for memory-bound kernels and achieved work/throughput for compute-bound kernels. Preserve an independent reference calculation.
- Debug with the repository's CUDA tools guidance (`cuda-gdb`, `compute-sanitizer`, device debug symbols) and capture correct command/environment/version details with benchmark results.

<a id="phase-5"></a>

## Phase 5 — Reverse-mode autograd

Autograd records graph nodes while Tensor operations execute under grad mode; backward schedules nodes whose dependencies are ready. A C++ `Node` is the engine's work unit, while Python `autograd.Function` bridges custom Python backward logic into the native graph. Generated derivative formulas and manual functions both exist.

- [mm derivative formulas](../../../OSS/pytorch/tools/autograd/derivatives.yaml#L1236-L1245) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/tools/autograd/derivatives.yaml#L1236-L1245)
- [Node, Python Function and engine relationship](../../../OSS/pytorch/torch/csrc/autograd/README.md#L1-L33) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/README.md#L1-L33)
- [autograd Node interface](../../../OSS/pytorch/torch/csrc/autograd/node.h#L120-L185) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/node.h#L120-L185)
- [evaluate one backward function](../../../OSS/pytorch/torch/csrc/autograd/engine.cpp#L1205-L1275) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/engine.cpp#L1205-L1275)
- [backward execution and GraphTask setup](../../../OSS/pytorch/torch/csrc/autograd/engine.cpp#L1472-L1558) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/engine.cpp#L1472-L1558)
- [Python custom autograd.Function surface](../../../OSS/pytorch/torch/autograd/function.py#L1-L120) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/autograd/function.py#L1-L120)
- [autograd regression test organization](../../../OSS/pytorch/test/test_autograd.py#L1-L100) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_autograd.py#L1-L100)

Read this in order: grad-mode dispatch wrapper -> saved tensors/next edges -> Node dependencies -> GraphTask/ready queues -> leaf accumulation/hooks. Backward is a concurrent engine path; reentrancy, worker queues, stream semantics and graph retention affect correctness. Prefer `gradcheck`/`gradgradcheck` where the operation is differentiable; test non-differentiable and view/in-place cases explicitly. Understand the lifetime/memory consequences of `retain_graph` and `create_graph`.

<a id="phase-6"></a>

## Phase 6 — Python frontend engineering and the production API

The best production Python lessons here are about stable contracts, explicit state and preserving debuggability across a large system:

1. **Keep the public surface narrow and typed.** Read API functions in `torch/`, overloads and `.pyi.in` templates together. Use `Protocol`, `TypedDict`, generics and type aliases where they explain the contract; avoid proliferating internal helpers into public API.
2. **Make state ownership visible.** `Module` owns parameters/buffers/submodules; `Optimizer` owns parameter groups and per-parameter state; `DataLoader` owns iterator/worker lifecycle. Follow `state_dict` and `load_state_dict` rather than assuming object construction is the full state contract.
3. **Preserve error locality.** Validate user inputs at the boundary with actionable messages. Keep errors structured enough that the user knows expected vs actual dtype/device/shape. C++ bindings need to translate C++ exceptions to Python without leaving the interpreter in an invalid error state.
4. **Treat imports and process state as real system interfaces.** Module initialization, random generators, global hooks, dispatch registrations, multiprocessing start methods and environment-based backend configuration are process-wide concerns.
5. **Design for scale without making control flow invisible.** Batch work instead of invoking Python for every scalar; reduce repeated allocations and conversions; keep cache keys and invalidation explicit. For compiler code, graph breaks and guards must be observable rather than silently changing semantics.
6. **Test behavior matrices, not one happy path.** PyTorch's `TestCase`, `assertEqual`, `@parametrize`, `instantiate_device_type_tests`, OpInfo and focused fake/meta tests exist to express dtype/device/shape/layout/autograd combinations. Use the closest local pattern.
7. **Compatibility is part of API quality.** Read deprecation and release policies before changing behavior. Maintain clear migration paths, stable serialization, reproducible build inputs and documented feature/backend support.
8. **Make production failures diagnosable.** Include actionable messages and preserve structured traces. Compiler errors may need both local artifacts and structured trace payloads; debug logs must not require an interactive shell in distributed jobs.
9. **Be careful with serialization and process boundaries.** Pickle can execute code; prefer safe `torch.load(..., weights_only=True)` when appropriate. Multiprocessing shares tensor storage and CUDA has fork constraints; read the multiprocessing notes before changing worker code.
10. **Treat packaging and imports as runtime behavior.** Read the PEP 517 build backend and package metadata before changing installation paths. Test source-tree, editable and built-wheel import behavior separately; optional native libraries, generated version/build metadata and platform wheels change which modules load and which backends are available.

Useful implementation reads:

- [optimizer parameter-group and state model](../../../OSS/pytorch/torch/optim/optimizer.py#L369-L445) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/optim/optimizer.py#L369-L445)
- [optimizer serialization contract](../../../OSS/pytorch/torch/optim/optimizer.py#L719-L790) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/optim/optimizer.py#L719-L790)
- [DataLoader constructor contract](../../../OSS/pytorch/torch/utils/data/dataloader.py#L148-L215) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/utils/data/dataloader.py#L148-L215)
- [iterator selection and lifetime](../../../OSS/pytorch/torch/utils/data/dataloader.py#L432-L510) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/utils/data/dataloader.py#L432-L510)
- [iterator state and batch retrieval](../../../OSS/pytorch/torch/utils/data/dataloader.py#L625-L755) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/utils/data/dataloader.py#L625-L755)
- [numerical comparison API](../../../OSS/pytorch/torch/testing/_comparison.py#L1415-L1485) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1415-L1485)
- [PyTorch TestCase conventions](../../../OSS/pytorch/torch/testing/_internal/common_utils.py#L4157-L4215) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_internal/common_utils.py#L4157-L4215)
- [PEP 517 build-system and scikit-build-core configuration](../../../OSS/pytorch/pyproject.toml#L3-L25) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/pyproject.toml#L3-L25)
- [legacy setup.py forwarding/deprecation behavior](../../../OSS/pytorch/setup.py#L1-L39) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/setup.py#L1-L39)
- [Multiprocessing notes](../../../OSS/pytorch/docs/source/notes/multiprocessing.md) · [large-scale deployment notes](../../../OSS/pytorch/docs/source/notes/large_scale_deployments.md) · [custom operators guide](../../../OSS/pytorch/docs/source/notes/custom_operators.md)

<a id="phase-7"></a>

## Phase 7 — `torch.compile`: Python frames to generated kernels

Separate eager semantics from compiler orchestration. `torch.compile` selects a frontend/backend combination; TorchDynamo intercepts Python frames, converts supported regions to FX graphs with guards, and can resume eager Python at graph breaks. AOTAutograd/functionalization/decompositions transform graphs for backend compilation. Inductor lowers and schedules work, then emits C++/Triton/device code or delegates to libraries.

- [torch.compile public API](../../../OSS/pytorch/torch/__init__.py#L3073-L3155) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/__init__.py#L3073-L3155)
- [frame-to-graph conversion entry](../../../OSS/pytorch/torch/_dynamo/convert_frame.py#L2581-L2668) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/convert_frame.py#L2581-L2668)
- [Inductor FX compilation entry](../../../OSS/pytorch/torch/_inductor/compile_fx.py#L3181-L3255) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/compile_fx.py#L3181-L3255)
- [inner compile and graph transformation flow](../../../OSS/pytorch/torch/_inductor/compile_fx.py#L1044-L1164) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/compile_fx.py#L1044-L1164)
- [AOTAutograd partition/capture route](../../../OSS/pytorch/torch/_functorch/aot_autograd.py#L1300-L1405) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_functorch/aot_autograd.py#L1300-L1405)
- [Triton code generation layer](../../../OSS/pytorch/torch/_inductor/codegen/triton.py#L1-L110) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/codegen/triton.py#L1-L110)
- [guard model and assumptions](../../../OSS/pytorch/torch/_dynamo/guards.py#L1-L100) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/guards.py#L1-L100)

When debugging, ask: where did graph capture stop; which guard invalidated; which decomposition changed the op set; what graph/cache key was produced; did compilation or execution fail; is the trace from eager, Dynamo, AOTAutograd or Inductor? Do not attribute a benchmark speedup to a kernel until compile/autotune, warm-up, synchronization and steady state are separated.

<a id="phase-8"></a>

## Phase 8 — `torch.export` and deployment contracts

`torch.export.export` captures normalized ATen graphs under explicit shape constraints and returns an `ExportedProgram`. It is an ahead-of-time graph contract; unlike a typical `torch.compile` call, it does not silently treat arbitrary Python execution as portable. Follow graph signature, lifted parameters/constants, range constraints, validation and serialization before looking at a backend.

- [export API and soundness constraints](../../../OSS/pytorch/torch/export/__init__.py#L59-L150) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L59-L150)
- [ExportedProgram state and metadata](../../../OSS/pytorch/torch/export/exported_program.py#L1104-L1195) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/exported_program.py#L1104-L1195)
- [module materialization and decompositions](../../../OSS/pytorch/torch/export/exported_program.py#L1513-L1585) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/exported_program.py#L1513-L1585)
- [program validation](../../../OSS/pytorch/torch/export/exported_program.py#L1735-L1775) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/exported_program.py#L1735-L1775)
- [ONNX exporter layer above captured graphs](../../../OSS/pytorch/torch/onnx/_internal/exporter/_core.py#L1-L80) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/onnx/_internal/exporter/_core.py#L1-L80)

Trace the transition from a Python `nn.Module` to an `ExportedProgram`, then inspect what a backend is expected to consume and validate. Shape constraints are part of program correctness; do not widen them or erase guards without a proof that the graph remains sound.

<a id="phase-9"></a>

## Phase 9 — Distributed execution

Distributed APIs separate user-level topology/process initialization, backend-specific process groups, tensor collectives and gradient synchronization. DDP's Python wrapper attaches reducer hooks; the C++ Reducer tracks bucket readiness and schedules communication through a `ProcessGroup`. This overlaps backward computation and collectives only when parameter/bucket order and communication semantics line up.

- [process-group initialization API](../../../OSS/pytorch/torch/distributed/distributed_c10d.py#L2272-L2360) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/distributed_c10d.py#L2272-L2360)
- [all_reduce contract](../../../OSS/pytorch/torch/distributed/distributed_c10d.py#L3845-L3915) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/distributed_c10d.py#L3845-L3915)
- [DDP initialization and user-facing state](../../../OSS/pytorch/torch/nn/parallel/distributed.py#L465-L535) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/parallel/distributed.py#L465-L535)
- [DDP forward/reducer hook path](../../../OSS/pytorch/torch/nn/parallel/distributed.py#L1360-L1450) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/parallel/distributed.py#L1360-L1450)
- [Reducer ownership and construction](../../../OSS/pytorch/torch/csrc/distributed/c10d/reducer.cpp#L87-L175) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/distributed/c10d/reducer.cpp#L87-L175)
- [DDP design notes](../../../OSS/pytorch/docs/source/notes/ddp.md) · [`torch/distributed/AGENTS.md`](../../../OSS/pytorch/torch/distributed/AGENTS.md)

Keep interfaces backend-generic; do not bake NCCL assumptions into `distributed_c10d.py`. Prefer event/barrier/future handshakes over sleeps, use bounded timeouts and clear failure recovery, and avoid unsafe pickle when reading checkpoint state. Study backend code in `torch/csrc/distributed/c10d/` only after understanding the Python ProcessGroup contract.

<a id="phase-10"></a>

## Phase 10 — Tests, benchmarks and debug workflow

The `test/` tree is not one uniform suite. Test files encode the public behavior contract; device-instantiation helpers expand a device-generic class to CPU/CUDA/XPU or constrained backends. `test/cpp/` uses native test harnesses. Fixtures, `expect` files, ONNX models and binary checkpoints may be inputs to tests rather than implementation.

- [device-generic Tensor tests and runner](../../../OSS/pytorch/test/test_torch.py#L12231-L12396) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L12231-L12396)
- [nn test conventions](../../../OSS/pytorch/test/test_nn.py#L1-L125) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_nn.py#L1-L125)
- [operator metadata / OpInfo tests](../../../OSS/pytorch/test/test_ops.py#L1-L130) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_ops.py#L1-L130)
- [C++ frontend test organization](../../../OSS/pytorch/test/cpp/api/README.md#L1-L35) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/cpp/api/README.md#L1-L35)
- [suite orchestrator](../../../OSS/pytorch/test/run_test.py#L1-L110) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/run_test.py#L1-L110)
- [Spin build/test/lint and Python testing guidance](../../../OSS/pytorch/CONTRIBUTING.md#L467-L570) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/CONTRIBUTING.md#L467-L570)
- [C++ build iteration guidance](../../../OSS/pytorch/CONTRIBUTING.md#L941-L1010) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/CONTRIBUTING.md#L941-L1010)
- [C++/CUDA debugging and measurement notes](../../../OSS/pytorch/CONTRIBUTING.md#L1194-L1315) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/CONTRIBUTING.md#L1194-L1315)

Before running a test locally, use `spin help` and the repo's current contributor instructions; select the smallest relevant test and device. The root `AGENTS.md` is stricter than ordinary project advice about permitted build commands. This guide does not run build, tests, lint or benchmark commands.

<a id="phase-11"></a>

## Phase 11 — Start contributing without drowning in the tree

Choose one low-risk behavior with a concise contract. For a public Tensor op, first read the closest tests and compare across dtype/device/layout. Then identify which file is authoritative:

| Change type | First source of truth | Then follow |
|---|---|---|
| Operator schema/aliasing/backend coverage | `aten/src/ATen/native/native_functions.yaml` | torchgen, dispatcher, native implementation, generated tests/headers |
| Autograd formula | `tools/autograd/derivatives.yaml` or a manual autograd function | generated autograd wrapper, engine graph, gradcheck and in-place/view tests |
| CPU kernel | `aten/src/ATen/native/` + CPU capability directory | `DispatchStub`, vectorization, scalar fallback and OpInfo tests |
| CUDA kernel | `aten/src/ATen/native/cuda/` plus op registration | device guard/stream, dtype dispatch, TensorIterator/launch, CUDA test matrix |
| Python API/Module behavior | `torch/` source and matching typing template | public docs, compatibility/deprecation policy, Python tests |
| Compiler behavior | `torch/_dynamo`, `torch/_functorch`, `torch/_inductor` | guards, graph breaks, decompositions, generated code, compiler tests/traces |
| Distributed behavior | `torch/distributed`, `torch/nn/parallel`, `torch/csrc/distributed` | ProcessGroup generic contract, reducer, multi-process tests and timeout recovery |
| Documentation | `docs/source/` and API docstrings | docs build/test guidance and versioned behavior claims |

A good first patch is a narrow regression test or documentation correction with a minimal reproducer. Read the full function and neighboring tests, then the implementation owner and relevant codegen output. Do not hand-edit generated artifacts. Follow CONTRIBUTING's issue/PR lifecycle and AI_POLICY's human review/disclosure requirements. Explain why the change belongs in this layer rather than a wrapper or backend.

## Production Python, C++, and CUDA study checklist

### Production Python

- State the public inputs, outputs, exceptions, mutation and side effects. Keep optional behavior explicit rather than relying on `None` as several unrelated modes.
- Use types to narrow state and document overloads, but keep runtime validation for user data. Prefer explicit invariant errors where an assertion might disappear under optimized Python.
- Design serialization and checkpoint evolution intentionally; test old/new state, device movement and partial loading.
- Make worker/process lifecycle, RNG seeding and error propagation visible. Never treat a deadlock as a timing problem until you inspect queues, locks, streams and worker shutdown.
- Benchmark the boundary users experience, not just a microkernel. Separate startup, data loading, compilation, synchronization and steady-state compute.
- Preserve API behavior across versions with deprecation periods and migration guidance. Keep error text actionable and logs useful in non-interactive production jobs.

### Modern C++ in PyTorch

- Learn C++20 basics, templates, concepts, `std::optional`, move semantics, RAII, atomics, futures and type-erasure in repo context. Read `c10` first because its type/ownership abstractions recur everywhere.
- Understand `Tensor` as a small ownership handle to `TensorImpl`; understand intrusive reference counting and storage separately from value semantics.
- Understand exception conversion through `torch/csrc`, exported symbol/ABI boundaries and generated bindings before writing Python extension code.
- Use checked boundary conditions and explicit errors; internal assertions are for framework invariants. Maintain generic interfaces above backend-specific implementations.
- When touching an extension/ABI, read [`docs/source/notes/libtorch_stable_abi.md`](../../../OSS/pytorch/docs/source/notes/libtorch_stable_abi.md); ordinary internal C++ symbols do not automatically constitute a stable external API.

### CUDA and accelerator kernels

- Learn host/device compilation boundaries, memory hierarchy, coalescing, occupancy, launch latency, warp divergence, atomics and synchronization before optimizing a PyTorch kernel.
- Trace device and stream selection through `DeviceGuard`/stream guards. Correctness includes allocator lifetime and stream ordering, not just arithmetic.
- Use typed dispatch, accumulation rules and `opmath_type`; test numerical tolerances and exceptional values. Half precision, bfloat16, complex, NaNs and denormals can change the safe implementation.
- Preserve shape, stride, alias, zero-size and error semantics. Kernel optimization is downstream of correct meta/shape behavior.
- Validate with device-generic tests and controlled benchmarks. Report GPU model, toolkit/compiler, architecture, dtype/shape/strides, warm-up, sync policy and variance.

## Suggested learning milestones

| Milestone | Deliverable | Evidence |
|---|---|---|
| 1. Tensor foundations | Draw Tensor / TensorImpl / Storage ownership and a view example | Can predict sizes, strides, aliasing and device key |
| 2. Operator vertical slice | Trace `mm` schema to CPU and CUDA implementation | Can name shape validation, backend dispatch and output ownership |
| 3. Autograd | Draw the mm backward graph and engine ready-queue flow | Can explain where saved state lives and how gradients accumulate |
| 4. Kernel systems | Explain TensorIterator indexing and write a tiny CPU/CUDA kernel on paper | Can reason about non-contiguous and tail cases |
| 5. Production Python | Implement a small typed module with state save/load and worker-safe randomness | Tests specify state, errors, dtype/device behavior |
| 6. Compiler | Trace a tiny `torch.compile` function from frame to generated kernel | Can explain graph breaks, guards and compile-vs-run measurements |
| 7. Export | Inspect one ExportedProgram and state its shape contract | Can explain why a future input satisfies the recorded assumptions |
| 8. Distributed | Trace DDP bucket readiness through a backend-generic ProcessGroup call | Can diagnose order, timeout and communication overlap issues |
| 9. Contribution | Submit a reviewed, minimal patch idea with the closest test identified | Change targets the correct source of truth and is reproducible |

## File-family traversal beyond the main path

Use the linked component guides to visit every assigned file. For large tests, group by subsystem and fixture owner; for generated sources, trace the generator and one generated result; for third-party integrations, read PyTorch's adapter and upstream API/license. Record per-file reading status in your notes (e.g. `deep-read`, `structure-scanned`, `fixture/asset`, `generated output`, `not applicable`). Do not mark a family complete just because one representative file was opened.

- `torch/`: user-facing Python, typing templates, compiler, FX, export, distributed, quantization, serialization, testing and runtime utilities.
- `torch/csrc/`: Python C-API bindings, C++ frontend, autograd, JIT/TorchScript, CUDA/MPS/XPU modules and distributed bindings.
- `aten/`: operator schemas; TensorIterator and core; native math; CPU, CUDA, MPS, sparse, quantized, MKL/cuDNN/oneDNN implementation families.
- `c10/`: fundamental value types, DispatchKeySet, device guards, allocators, intrusive ownership, logging and platform abstractions.
- `torchgen/` + `tools/codegen/` + `tools/autograd/`: parse operator metadata and emit wrappers/derivatives; read schema/templates/generators before any generated artifact.
- `test/`: Python, C++, backend-specific, distributed, export/compiler, serialization, ONNX, reference and expectation tests plus assets.
- `docs/`, `benchmarks/`, `scripts/`, `cmake/`, `.ci/`, `.github/`: user contract, performance evidence, workflows and build/developer infrastructure.
- `third_party/`, `caffe2/`, `android/`, `functorch/`: integrations, legacy compatibility, mobile and transformations; determine current support from code and docs instead of inferring from folder presence.

## Component guide library

The library has 102 component guides with disjoint scopes covering all 22,407 tracked files at this commit. Each guide lists every assigned path as a local clickable file link and provides a role hint extracted from the whole file's declarations, docstring, headings, configuration keys or asset type. These are coverage aids, not claims of line-by-line comprehension.

### Repository policy, build, tools and docs

| Component | Files | Guide |
|---|---:|---|
| 001 · .github / direct files, ISSUE_TEMPLATE, actions, auto-pr-triage, more | 179 | [Open guide](components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md) |
| 002 · .github / workflows | 161 | [Open guide](components/002-github-workflows.md) |
| 003 · aten / direct files, tools | 4 | [Open guide](components/003-aten-direct-files-tools.md) |
| 021 · benchmarks / direct files, data, diffusion, distributed, more | 239 | [Open guide](components/021-benchmarks-direct-files-data-diffusion-distributed-more.md) |
| 024 · c10 / direct files, benchmark, core, cuda, more | 262 | [Open guide](components/024-c10-direct-files-benchmark-core-cuda-more.md) |
| 025 · c10 / util, xpu | 185 | [Open guide](components/025-c10-util-xpu.md) |
| 026 · docs / direct files, cpp | 77 | [Open guide](components/026-docs-direct-files-cpp.md) |
| 029 · repository root / .ci, .claude, .ctags.d, .devcontainer, more | 229 | [Open guide](components/029-repository-root-ci-claude-ctags-d-devcontainer-more.md) |
| 030 · repository root / android, binaries, caffe2, cmake | 237 | [Open guide](components/030-repository-root-android-binaries-caffe2-cmake.md) |
| 031 · repository root / direct files, .agents | 85 | [Open guide](components/031-repository-root-direct-files-agents.md) |
| 032 · repository root / functorch, mypy_plugins, scripts, third_party | 258 | [Open guide](components/032-repository-root-functorch-mypy-plugins-scripts-third-party.md) |
| 033 · repository root / torchgen | 89 | [Open guide](components/033-repository-root-torchgen.md) |
| 034 · test / cpp | 291 | [Open guide](components/034-test-cpp.md) |
| 035 · test / cpp_extensions | 229 | [Open guide](components/035-test-cpp-extensions.md) |
| 036 · test / cpython, custom_backend, custom_operator, distributions | 231 | [Open guide](components/036-test-cpython-custom-backend-custom-operator-distributions.md) |
| 037 · test / direct files, ao, autograd, backends, more | 192 | [Open guide](components/037-test-direct-files-ao-autograd-backends-more.md) |
| 038 · test / dynamo, error_messages, expect, export, more | 265 | [Open guide](components/038-test-dynamo-error-messages-expect-export-more.md) |
| 039 · test / functorch, fx, higher_order_ops, hw_classification_testdata, more | 270 | [Open guide](components/039-test-functorch-fx-higher-order-ops-hw-classification-testdata-more.md) |
| 040 · test / quantization, scripts, spincli, strobelight, more | 200 | [Open guide](components/040-test-quantization-scripts-spincli-strobelight-more.md) |
| 078 · tools / direct files, alerts, amd_build, autograd, more | 281 | [Open guide](components/078-tools-direct-files-alerts-amd-build-autograd-more.md) |
| 079 · tools / stats, test, testing, torchtlx, more | 155 | [Open guide](components/079-tools-stats-test-testing-torchtlx-more.md) |
| 080 · torch / _export, _functorch, _higher_order_ops, _lazy, more | 290 | [Open guide](components/080-torch-export-functorch-higher-order-ops-lazy-more.md) |
| 081 · torch / _numpy, _prims, _prims_common, _refs, more | 148 | [Open guide](components/081-torch-numpy-prims-prims-common-refs-more.md) |
| 082 · torch / ao, autograd, backends, compiler, more | 273 | [Open guide](components/082-torch-ao-autograd-backends-compiler-more.md) |
| 083 · torch / direct files, _C, _C_flatbuffer, _awaits, more | 226 | [Open guide](components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) |
| 084 · torch / distributions, export, fft, foreach, more | 296 | [Open guide](components/084-torch-distributions-export-fft-foreach-more.md) |
| 085 · torch / masked, monitor, mps, mtia, more | 281 | [Open guide](components/085-torch-masked-monitor-mps-mtia-more.md) |
| 086 · torch / onnx, optim, package, profiler, more | 200 | [Open guide](components/086-torch-onnx-optim-package-profiler-more.md) |
| 087 · torch / testing, utils | 295 | [Open guide](components/087-torch-testing-utils.md) |
| 088 · torch / xpu | 8 | [Open guide](components/088-torch-xpu.md) |

### ATen operators and backends

| Component | Files | Guide |
|---|---:|---|
| 004 · aten/src / direct files, THC | 4 | [Open guide](components/004-aten-src-direct-files-thc.md) |
| 005 · aten/src/ATen / core, cpu | 221 | [Open guide](components/005-aten-src-aten-core-cpu.md) |
| 006 · aten/src/ATen / cuda, cudnn, detail, functorch, more | 289 | [Open guide](components/006-aten-src-aten-cuda-cudnn-detail-functorch-more.md) |
| 007 · aten/src/ATen / direct files, accelerator, benchmarks | 159 | [Open guide](components/007-aten-src-aten-direct-files-accelerator-benchmarks.md) |
| 008 · aten/src/ATen / test, vulkan, xpu | 123 | [Open guide](components/008-aten-src-aten-test-vulkan-xpu.md) |
| 009 · aten/src/ATen/native / cpu, cudnn, hip, kleidiai, more | 233 | [Open guide](components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md) |
| 010 · aten/src/ATen/native / direct files, ao_sparse | 254 | [Open guide](components/010-aten-src-aten-native-direct-files-ao-sparse.md) |
| 011 · aten/src/ATen/native / mkldnn, mps | 291 | [Open guide](components/011-aten-src-aten-native-mkldnn-mps.md) |
| 012 · aten/src/ATen/native / nested, sparse, transformers, ufunc, more | 193 | [Open guide](components/012-aten-src-aten-native-nested-sparse-transformers-ufunc-more.md) |
| 013 · aten/src/ATen/native / vulkan, xnnpack, xpu | 232 | [Open guide](components/013-aten-src-aten-native-vulkan-xnnpack-xpu.md) |
| 014 · aten/src/ATen/native/cuda / cutlass_extensions, linalg | 31 | [Open guide](components/014-aten-src-aten-native-cuda-cutlass-extensions-linalg.md) |
| 015 · aten/src/ATen/native/cuda / direct files (file batch 1 of 2) | 300 | [Open guide](components/015-aten-src-aten-native-cuda-direct-files-file-batch-1-of-2.md) |
| 016 · aten/src/ATen/native/cuda / direct files (file batch 2 of 2) | 15 | [Open guide](components/016-aten-src-aten-native-cuda-direct-files-file-batch-2-of-2.md) |
| 017 · aten/src/ATen/native/quantized / direct files, cuda, cudnn | 38 | [Open guide](components/017-aten-src-aten-native-quantized-direct-files-cuda-cudnn.md) |
| 018 · aten/src/ATen/native/quantized/cpu / direct files, kernels | 65 | [Open guide](components/018-aten-src-aten-native-quantized-cpu-direct-files-kernels.md) |
| 019 · aten/src/ATen/native/quantized/cpu/qnnpack / direct files, bench, cmake, deps, more | 290 | [Open guide](components/019-aten-src-aten-native-quantized-cpu-qnnpack-direct-files-bench-cmake-deps.md) |
| 020 · aten/src/ATen/native/quantized/cpu/qnnpack / wrappers | 99 | [Open guide](components/020-aten-src-aten-native-quantized-cpu-qnnpack-wrappers.md) |

### Python, compiler, distributed and C++ frontends

| Component | Files | Guide |
|---|---:|---|
| 089 · torch/_inductor / direct files, analysis, autoheuristic, codegen, more | 299 | [Open guide](components/089-torch-inductor-direct-files-analysis-autoheuristic-codegen-more.md) |
| 090 · torch/_inductor / heuristics, kernel, lookup_table, package, more | 157 | [Open guide](components/090-torch-inductor-heuristics-kernel-lookup-table-package-more.md) |
| 091 · torch/csrc / autograd, cpu, cuda, dynamo, more | 281 | [Open guide](components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md) |
| 092 · torch/csrc / direct files, acc, api | 296 | [Open guide](components/092-torch-csrc-direct-files-acc-api.md) |
| 093 · torch/csrc / lazy, monitor, mps, mtia, more | 109 | [Open guide](components/093-torch-csrc-lazy-monitor-mps-mtia-more.md) |
| 094 · torch/csrc / profiler, stable, tensor | 274 | [Open guide](components/094-torch-csrc-profiler-stable-tensor.md) |
| 095 · torch/csrc / utils, xpu | 86 | [Open guide](components/095-torch-csrc-utils-xpu.md) |
| 096 · torch/csrc/distributed / direct files, autograd, c10d, fsdp | 260 | [Open guide](components/096-torch-csrc-distributed-direct-files-autograd-c10d-fsdp.md) |
| 097 · torch/csrc/distributed / rpc | 64 | [Open guide](components/097-torch-csrc-distributed-rpc.md) |
| 098 · torch/csrc/jit / direct files, api, backends, codegen, more | 270 | [Open guide](components/098-torch-csrc-jit-direct-files-api-backends-codegen-more.md) |
| 099 · torch/csrc/jit / passes, python | 269 | [Open guide](components/099-torch-csrc-jit-passes-python.md) |
| 100 · torch/csrc/jit / runtime, serialization, tensorexpr, testing | 232 | [Open guide](components/100-torch-csrc-jit-runtime-serialization-tensorexpr-testing.md) |
| 101 · torch/distributed / direct files, _backends, _composable, _hooks, more | 298 | [Open guide](components/101-torch-distributed-direct-files-backends-composable-hooks-more.md) |
| 102 · torch/distributed / optim, pipelining, rpc, tensor | 103 | [Open guide](components/102-torch-distributed-optim-pipelining-rpc-tensor.md) |

### Tests, fixtures and executable contracts

| Component | Files | Guide |
|---|---:|---|
| 041 · test/compiled_autograd_skips / direct files (file batch 1 of 5) | 300 | [Open guide](components/041-test-compiled-autograd-skips-direct-files-file-batch-1-of-5.md) |
| 042 · test/compiled_autograd_skips / direct files (file batch 2 of 5) | 300 | [Open guide](components/042-test-compiled-autograd-skips-direct-files-file-batch-2-of-5.md) |
| 043 · test/compiled_autograd_skips / direct files (file batch 3 of 5) | 300 | [Open guide](components/043-test-compiled-autograd-skips-direct-files-file-batch-3-of-5.md) |
| 044 · test/compiled_autograd_skips / direct files (file batch 4 of 5) | 300 | [Open guide](components/044-test-compiled-autograd-skips-direct-files-file-batch-4-of-5.md) |
| 045 · test/compiled_autograd_skips / direct files (file batch 5 of 5) | 13 | [Open guide](components/045-test-compiled-autograd-skips-direct-files-file-batch-5-of-5.md) |
| 046 · test/distributed / direct files, _composable, _pycute, _shard, more | 296 | [Open guide](components/046-test-distributed-direct-files-composable-pycute-shard-more.md) |
| 047 · test/distributed / tensor | 47 | [Open guide](components/047-test-distributed-tensor.md) |
| 048 · test/dynamo_expected_failures / direct files (file batch 1 of 12) | 300 | [Open guide](components/048-test-dynamo-expected-failures-direct-files-file-batch-1-of-12.md) |
| 049 · test/dynamo_expected_failures / direct files (file batch 10 of 12) | 300 | [Open guide](components/049-test-dynamo-expected-failures-direct-files-file-batch-10-of-12.md) |
| 050 · test/dynamo_expected_failures / direct files (file batch 11 of 12) | 300 | [Open guide](components/050-test-dynamo-expected-failures-direct-files-file-batch-11-of-12.md) |
| 051 · test/dynamo_expected_failures / direct files (file batch 12 of 12) | 205 | [Open guide](components/051-test-dynamo-expected-failures-direct-files-file-batch-12-of-12.md) |
| 052 · test/dynamo_expected_failures / direct files (file batch 2 of 12) | 300 | [Open guide](components/052-test-dynamo-expected-failures-direct-files-file-batch-2-of-12.md) |
| 053 · test/dynamo_expected_failures / direct files (file batch 3 of 12) | 300 | [Open guide](components/053-test-dynamo-expected-failures-direct-files-file-batch-3-of-12.md) |
| 054 · test/dynamo_expected_failures / direct files (file batch 4 of 12) | 300 | [Open guide](components/054-test-dynamo-expected-failures-direct-files-file-batch-4-of-12.md) |
| 055 · test/dynamo_expected_failures / direct files (file batch 5 of 12) | 300 | [Open guide](components/055-test-dynamo-expected-failures-direct-files-file-batch-5-of-12.md) |
| 056 · test/dynamo_expected_failures / direct files (file batch 6 of 12) | 300 | [Open guide](components/056-test-dynamo-expected-failures-direct-files-file-batch-6-of-12.md) |
| 057 · test/dynamo_expected_failures / direct files (file batch 7 of 12) | 300 | [Open guide](components/057-test-dynamo-expected-failures-direct-files-file-batch-7-of-12.md) |
| 058 · test/dynamo_expected_failures / direct files (file batch 8 of 12) | 300 | [Open guide](components/058-test-dynamo-expected-failures-direct-files-file-batch-8-of-12.md) |
| 059 · test/dynamo_expected_failures / direct files (file batch 9 of 12) | 300 | [Open guide](components/059-test-dynamo-expected-failures-direct-files-file-batch-9-of-12.md) |
| 060 · test/dynamo_skips / direct files (file batch 1 of 14) | 300 | [Open guide](components/060-test-dynamo-skips-direct-files-file-batch-1-of-14.md) |
| 061 · test/dynamo_skips / direct files (file batch 10 of 14) | 300 | [Open guide](components/061-test-dynamo-skips-direct-files-file-batch-10-of-14.md) |
| 062 · test/dynamo_skips / direct files (file batch 11 of 14) | 300 | [Open guide](components/062-test-dynamo-skips-direct-files-file-batch-11-of-14.md) |
| 063 · test/dynamo_skips / direct files (file batch 12 of 14) | 300 | [Open guide](components/063-test-dynamo-skips-direct-files-file-batch-12-of-14.md) |
| 064 · test/dynamo_skips / direct files (file batch 13 of 14) | 300 | [Open guide](components/064-test-dynamo-skips-direct-files-file-batch-13-of-14.md) |
| 065 · test/dynamo_skips / direct files (file batch 14 of 14) | 102 | [Open guide](components/065-test-dynamo-skips-direct-files-file-batch-14-of-14.md) |
| 066 · test/dynamo_skips / direct files (file batch 2 of 14) | 300 | [Open guide](components/066-test-dynamo-skips-direct-files-file-batch-2-of-14.md) |
| 067 · test/dynamo_skips / direct files (file batch 3 of 14) | 300 | [Open guide](components/067-test-dynamo-skips-direct-files-file-batch-3-of-14.md) |
| 068 · test/dynamo_skips / direct files (file batch 4 of 14) | 300 | [Open guide](components/068-test-dynamo-skips-direct-files-file-batch-4-of-14.md) |
| 069 · test/dynamo_skips / direct files (file batch 5 of 14) | 300 | [Open guide](components/069-test-dynamo-skips-direct-files-file-batch-5-of-14.md) |
| 070 · test/dynamo_skips / direct files (file batch 6 of 14) | 300 | [Open guide](components/070-test-dynamo-skips-direct-files-file-batch-6-of-14.md) |
| 071 · test/dynamo_skips / direct files (file batch 7 of 14) | 300 | [Open guide](components/071-test-dynamo-skips-direct-files-file-batch-7-of-14.md) |
| 072 · test/dynamo_skips / direct files (file batch 8 of 14) | 300 | [Open guide](components/072-test-dynamo-skips-direct-files-file-batch-8-of-14.md) |
| 073 · test/dynamo_skips / direct files (file batch 9 of 14) | 300 | [Open guide](components/073-test-dynamo-skips-direct-files-file-batch-9-of-14.md) |
| 074 · test/inductor / direct files, cpp, extension_backends | 243 | [Open guide](components/074-test-inductor-direct-files-cpp-extension-backends.md) |
| 075 · test/inductor / pallas_expected_failures, pallas_skip_tests | 108 | [Open guide](components/075-test-inductor-pallas-expected-failures-pallas-skip-tests.md) |
| 076 · test/inductor_expected_failures / direct files (file batch 1 of 2) | 300 | [Open guide](components/076-test-inductor-expected-failures-direct-files-file-batch-1-of-2.md) |
| 077 · test/inductor_expected_failures / direct files (file batch 2 of 2) | 63 | [Open guide](components/077-test-inductor-expected-failures-direct-files-file-batch-2-of-2.md) |

### Documentation

| Component | Files | Guide |
|---|---:|---|
| 027 · docs/source / direct files, _static, _templates, accelerator, more | 274 | [Open guide](components/027-docs-source-direct-files-static-templates-accelerator-more.md) |
| 028 · docs/source / user_guide, utils | 79 | [Open guide](components/028-docs-source-user-guide-utils.md) |

### Benchmarks

| Component | Files | Guide |
|---|---:|---|
| 022 · benchmarks/dynamo / direct files, ci_expected_accuracy, genai_layers, microbenchmarks | 278 | [Open guide](components/022-benchmarks-dynamo-direct-files-ci-expected-accuracy-genai-layers-microbe.md) |
| 023 · benchmarks/dynamo / pr_time_benchmarks | 28 | [Open guide](components/023-benchmarks-dynamo-pr-time-benchmarks.md) |


## Coverage boundary and reading status

Component scopes were generated from `git ls-files` at `ec57b6910b07c180a33fc6ad614effe5e9772ffd` and assign each tracked path exactly once. They include PyTorch's own `.agents/` metadata; the separate sibling `Desktop/OSS/Agent-Reach` repository is excluded. Binary assets/fixtures are identified by type and size because they cannot be read as source prose. Role hints are generated by full-file AST/declaration/heading/config scans and path context. The architecture route above contains deeper source tracing, but these inventories do **not** establish that every line in all 22,407 tracked files was manually or semantically reviewed. Continue through the component ledgers and read files in full as you study.

No PyTorch build, tests, lints or benchmarks were run while preparing these guides. The source checkout remains untouched.
