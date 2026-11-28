# llama.cpp Repository Map

This guide is a code-first route through the pinned llama.cpp checkout. It pairs a systems overview and staged reading plan with component pages that assign every tracked repository path exactly once. Use it to learn how GGUF weights become GGML graphs, how graphs execute across CPU/GPU backends, and how the library is surfaced through CLIs, servers, mobile apps, and tests.

**Repository:** [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)  
**Pinned commit:** [786da85942d22520a5384a7a8f447422a6b4994e](https://github.com/ggml-org/llama.cpp/commit/786da85942d22520a5384a7a8f447422a6b4994e)  
**Local checkout:** [OSS/llama.cpp](../../../OSS/llama.cpp)  
**Tracked path inventory:** 4815 paths assigned to 261 component pages. The checkout was clean when inspected. The inventory and symbol anchors provide systematic coverage; deep semantic reading is concentrated in the core runtime, GGML, quantization, server, and CUDA paths below, not every line of every tracked file.

## The inference path from input to token

1. **Public boundary and setup.** [include/llama.h:L1](../../../OSS/llama.cpp/include/llama.h#L1) defines the C-facing API and opaque model/context/sampler handles. Applications create model/context parameters and call exported functions; C++ implementation stays behind this boundary. Begin at [src/llama.cpp:L379](../../../OSS/llama.cpp/src/llama.cpp#L379) and the load entry point at [L459](../../../OSS/llama.cpp/src/llama.cpp#L459).
2. **Model files and ownership.** The loader parses GGUF metadata and tensor descriptors, resolves architecture/tokenizer information, maps or reads tensor data, and constructs the runtime model. See [llama-model-loader.cpp:L537](../../../OSS/llama.cpp/src/llama-model-loader.cpp#L537) and compare its expectations with [convert_hf_to_gguf.py](../../../OSS/llama.cpp/convert_hf_to_gguf.py) and [gguf-py](../../../OSS/llama.cpp/gguf-py/gguf).
3. **Tokenizer and prompt.** [llama-vocab.cpp:L4651](../../../OSS/llama.cpp/src/llama-vocab.cpp#L4651) implements the vocabulary tokenization entry point; common/template utilities above it format chat prompts and special tokens. Trace callers from prompt construction and server request handling.
4. **Architecture graph.** Architecture code consumes tensor names/hyperparameters and builds GGML operations for each layer. [llama-model.cpp:L3596](../../../OSS/llama.cpp/src/llama-model.cpp#L3596) is the common graph build boundary; model-family graph builders live under [src/models](../../../OSS/llama.cpp/src/models). Compare a dense transformer, an MoE, and a recurrent/hybrid graph.
5. **GGML tensors, graph, scheduling.** Operations create graph nodes with explicit type, dimensions, and strides; backend scheduling assigns nodes to devices and plans buffers/transfers. Read [ggml.h:L1321](../../../OSS/llama.cpp/ggml/include/ggml.h#L1321) for ggml_mul_mat, [ggml.c:L3397](../../../OSS/llama.cpp/ggml/src/ggml.c#L3397) for operation construction, [ggml-backend.cpp:L810](../../../OSS/llama.cpp/ggml/src/ggml-backend.cpp#L810) for graph compute, and [CUDA dispatch:L2577](../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L2577).
6. **Decode and memory state.** A context owns mutable decode state such as sequence/KV memory and batch bookkeeping. Follow initialization at [llama-context.cpp:L4454](../../../OSS/llama.cpp/src/llama-context.cpp#L4454), decode at [L5066](../../../OSS/llama.cpp/src/llama-context.cpp#L5066), and exported llama_decode at [L5084](../../../OSS/llama.cpp/src/llama-context.cpp#L5084). Pay attention to cache positions, sequence IDs, partial batches, and returned logits.
7. **Sampling and orchestration.** The sampler pipeline transforms logits and selects the next token; CLI/server layers own prompt policy, cancellation, streaming, and output framing. Read sampler-chain setup at [llama-sampler.cpp:L871](../../../OSS/llama.cpp/src/llama-sampler.cpp#L871), server task routing at [server-context.cpp:L2981](../../../OSS/llama.cpp/tools/server/server-context.cpp#L2981), and model startup at [L5169](../../../OSS/llama.cpp/tools/server/server-context.cpp#L5169).

## C++ mental model

The public API presents a C ABI while implementation uses C++ objects and helpers. Follow each opaque handle from create through use to free; model weights and context state have distinct lifetimes. Read constructors, destructors, and cleanup paths before assuming who owns mapped tensors, buffers, sampler chains, or backend resources.

Templates specialize GGML type traits, quantized block layouts, and operation implementations. CUDA templates and explicit instantiation files compile concrete combinations of types and kernels. Keep dimensions, strides, alignment, and block size visible while reading. The project favors direct control flow and straightforward loops because portability and compiler behavior matter.

The ownership model is visible in the code. The model interface has a virtual destructor and architecture hooks in [llama-model.h:L1009](../../../OSS/llama.cpp/src/llama-model.h#L1009) and [llama-model.h:L1065](../../../OSS/llama.cpp/src/llama-model.h#L1065); graph construction returns an owning std::unique_ptr at [L1073](../../../OSS/llama.cpp/src/llama-model.h#L1073), and the implementation is hidden behind a unique_ptr pimpl at [L1081](../../../OSS/llama.cpp/src/llama-model.h#L1081). Read these as concrete ownership/lifetime decisions: the model controls its private implementation and a graph context has one clear owner. The context also owns its batch allocator through a unique pointer at [llama-context.h:L390](../../../OSS/llama.cpp/src/llama-context.h#L390). Inspect destruction order and error exits before replacing these owners or storing references.

The backend interface demonstrates another C++/ABI lesson: GGML’s backend boundary is a C-style function table, not a C++ virtual class. [ggml-backend-impl.h:L140](../../../OSS/llama.cpp/ggml/src/ggml-backend-impl.h#L140) defines callbacks for lifetime, async tensor movement, synchronization, graph planning, and compute. The scheduler calls different backends through an operation table while keeping the public-facing structures C-compatible. In contrast, model architecture uses virtual hooks to select concrete load/graph behavior. Compare both forms of dispatch.

Templates specialize behavior where types/layouts are compile-time facts. The model loader has typed metadata accessors beginning at [llama-model-loader.h:L190](../../../OSS/llama.cpp/src/llama-model-loader.h#L190); CUDA flash-attention kernels specialize dimensions and K/V types in [fattn.cu:L162](../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cu#L162). In quantized MMQ, runtime type selection reaches a template specialization in [mmq.cu:L8](../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq.cu#L8), and the templated kernel is launched with grid/block/shared-memory/stream parameters in [mmq.cuh:L1525](../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq.cuh#L1525). Learn which facts are runtime dispatch conditions and which become template parameters; this is the key to reading CUDA compile-time coverage.

Concurrency also has concrete ownership rules. CPU work is split through parallel_for and worker-thread creation in [ggml-cpu/amx/common.h:L61](../../../OSS/llama.cpp/ggml/src/ggml-cpu/amx/common.h#L61). CUDA device coordination uses mutexes, condition variables, atomics, and RAII locks in [ggml-cuda.cu:L984](../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L984). The server has a reader thread and atomic end flag at [server-context.cpp:L6230](../../../OSS/llama.cpp/tools/server/server-context.cpp#L6230). Compare what each lock protects, who joins/waits, and whether work is only enqueued asynchronously or actually synchronized. Never infer thread safety from an object’s C++ type alone.

Concurrency appears in CPU worker-thread kernels, backend device streams/events, server slots and asynchronous tasks, and UI token streams. Distinguish graph-level parallelism, kernel parallelism, and request scheduling. A change in one layer does not by itself make another layer thread-safe.

ABI and compatibility matter at the C boundary. Public enum values, struct layout/initialization, function signatures, and GGUF metadata/tensor names have downstream consumers. Check bindings and mobile clients when changing public declarations.

## Quantization and CUDA: learn the data contract before the kernel

Quantization is a storage format plus arithmetic contract. For each type, learn block size, scale/minimum encoding, packed values, dequantization order, and supported dot-product paths. Compare reference quantization at [ggml-quants.c:L110](../../../OSS/llama.cpp/ggml/src/ggml-quants.c#L110) with CPU kernels and CUDA mmq/mmvq/mmvf. Some CUDA paths consume packed blocks directly rather than materializing full-precision weights.

Trace CUDA from GGML operation/type/shape → backend support and buffer placement → [ggml_cuda_compute_forward](../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L2577) → kernel wrapper → template/type specialization → launch geometry and shared-memory/register assumptions → numerical comparison in [backend tests](../../../OSS/llama.cpp/tests/test-backend-ops.cpp). Device selection and architecture tuning can choose different paths. Correctness depends on layout and boundaries as much as arithmetic; inspect odd dimensions, supported quant blocks, strided views, and target architectures.

OpenCL, Vulkan, SYCL, Metal, CPU, Hexagon, OpenVINO, WebGPU, ExecuTorch and other backends have different capability and deployment constraints. Source presence alone does not guarantee a type/shape/device combination is supported; inspect capability predicates and build flags.

## Staged traversal

### Stage 1: API and one small program

Read include/llama.h, examples/simple, examples/simple-chat, and common argument/configuration code. Map ownership: model → context → token batch → decode → logits/sampler → cleanup. Mark which calls are public ABI and which helpers are internal.

### Stage 2: GGUF and model loading

Follow one model from converter to GGUF metadata/tensor naming to llama_model_loader and architecture selection. Study tokenizer metadata and special tokens beside tensor descriptors. Then inspect one architecture implementation from registry through graph builder.

### Stage 3: Graphs and backend scheduling

Trace one transformer layer from architecture code into matrix multiplication, normalization, RoPE, attention, and feed-forward operations. Learn dimensions/strides and where CPU or an accelerator claims each node. Compare scheduler allocation with backend graph compute.

### Stage 4: Decode, KV memory, and sampling

Follow a prefill batch and a single-token decode through context state, KV updates, graph execution, logits retrieval, and sampler chain. Identify the boundary between model math and request policy. Use context and sampler tests for reset, sequence, and edge-case behavior.

### Stage 5: Quantization and optimized kernels

Start with a reference quantizer/dequantizer and work out one toy block by hand. Compare CPU SIMD and CUDA paths, packed layouts, and dispatch conditions. Read quantization and backend-op tests before suggesting optimization.

### Stage 6: Server, mobile, and application integrations

Trace a server request from HTTP route to task/slot, prompt/template parsing, decode loop, streaming response, and cancellation. Compare examples/llama.android, examples/llama.swiftui, and the Svelte UI to see how wrappers use the public API and server protocol. These surfaces expose compatibility obligations beyond the core library.

### Stage 7: Contribution loop

Read [CONTRIBUTING.md](../../../OSS/llama.cpp/CONTRIBUTING.md) and [AGENTS.md](../../../OSS/llama.cpp/AGENTS.md) before code work. They ask contributors to understand every submitted line, keep changes simple, follow formatting conventions, and provide evidence for quantization changes. Validate new model support on CPU first. The AI policy requires disclosure for AI-generated code in a PR and human review; issue/PR text should be authored by the contributor. Check existing issues/PRs and use a focused test/build target.

## Test and build map

- **Numerical backend behavior:** tests/test-backend-ops.cpp and tests/test-quantize* compare operation behavior across types/devices.
- **Runtime contracts:** tests/llama-context, sampler, tokenizer, grammar, model loading, and integration tests exercise API state and output.
- **Server protocol:** tools/server/tests exercise request/response behavior; pair tests with route, task, and streaming code.
- **Feature selection:** top-level CMake, ggml/src/CMakeLists.txt, backend CMake files, presets, and CI workflows show which options compile each path.
- **Do not infer support from source existence alone:** inspect build options and capability checks for the requested type, shape, and device.

## Repository coverage and limits

- Inventory source: git ls-files at commit 786da85942d2; 4815 tracked paths were assigned to exactly one component page, with duplicate/gap assertions during generation.
- Most common file extensions: .cpp: 806, .ts: 742, .svelte: 621, .h: 362, .cl: 295, .py: 272, .cu: 212, .comp: 170, .md: 147, .txt: 111, .c: 106, .cuh: 99.
- Each component ledger has a checkbox and local/pinned-upstream link for every assigned file, plus a declaration/implementation line anchor when the lightweight symbol scan found one; empty marker files use path-only links.
- A path ledger and symbol scan are not semantic line-by-line review. Focused source inspection covered API/model loading, context/decode, vocabulary/sampling, graph/backend/quantization, server routing, and CUDA dispatch. The full UI, vendor, generated/template, fixture, and long-tail backend inventory is mapped for later study rather than claimed as fully read.

## Component index

| Component guide | Tracked paths |
|---|---:|
| [CI Root And Shared Files](components/ci-root-and-shared-files.md) | 3 |
| [CMake Root And Shared Files](components/cmake-root-and-shared-files.md) | 14 |
| [Common Core Arguments Chat And Io](components/common-core-arguments-chat-and-io.md) | 66 |
| [Common Jinja Template Engine](components/common-jinja-template-engine.md) | 14 |
| [Common Model Specific Chat Parsers](components/common-model-specific-chat-parsers.md) | 24 |
| [Conversion Scripts A F](components/conversion-scripts-a-f.md) | 35 |
| [Conversion Scripts G M](components/conversion-scripts-g-m.md) | 53 |
| [Conversion Scripts N S](components/conversion-scripts-n-s.md) | 30 |
| [Conversion Scripts T Z](components/conversion-scripts-t-z.md) | 15 |
| [Devops Nix](components/devops-nix.md) | 10 |
| [Devops Root And Shared Files](components/devops-root-and-shared-files.md) | 14 |
| [Docs Android](components/docs-android.md) | 1 |
| [Docs Backend](components/docs-backend.md) | 18 |
| [Docs Development](components/docs-development.md) | 6 |
| [Docs Multimodal](components/docs-multimodal.md) | 14 |
| [Docs Ops](components/docs-ops.md) | 14 |
| [Docs Root](components/docs-root.md) | 21 |
| [Examples Batched](components/examples-batched.md) | 3 |
| [Examples Batched Swift](components/examples-batched-swift.md) | 5 |
| [Examples CMakelists Txt](components/examples-cmakelists-txt.md) | 1 |
| [Examples Convert Legacy Llama Py](components/examples-convert-legacy-llama-py.md) | 1 |
| [Examples Convert Llama2c To GGML](components/examples-convert-llama2c-to-ggml.md) | 3 |
| [Examples Debug](components/examples-debug.md) | 3 |
| [Examples Deprecation Warning](components/examples-deprecation-warning.md) | 2 |
| [Examples Diffusion](components/examples-diffusion.md) | 5 |
| [Examples Embedding](components/examples-embedding.md) | 3 |
| [Examples Eval Callback](components/examples-eval-callback.md) | 3 |
| [Examples Gen Docs](components/examples-gen-docs.md) | 2 |
| [Examples GGUF](components/examples-gguf.md) | 2 |
| [Examples GGUF Hash](components/examples-gguf-hash.md) | 3 |
| [Examples Idle](components/examples-idle.md) | 3 |
| [Examples Llama Android](components/examples-llama-android.md) | 57 |
| [Examples Llama Eval](components/examples-llama-eval.md) | 6 |
| [Examples Llama SwiftUI](components/examples-llama-swiftui.md) | 15 |
| [Examples Lookahead](components/examples-lookahead.md) | 3 |
| [Examples Lookup](components/examples-lookup.md) | 6 |
| [Examples Model Conversion](components/examples-model-conversion.md) | 35 |
| [Examples Parallel](components/examples-parallel.md) | 3 |
| [Examples Passkey](components/examples-passkey.md) | 3 |
| [Examples Retrieval](components/examples-retrieval.md) | 3 |
| [Examples Simple](components/examples-simple.md) | 3 |
| [Examples Simple Chat](components/examples-simple-chat.md) | 3 |
| [Examples Simple CMake Pkg](components/examples-simple-cmake-pkg.md) | 3 |
| [Examples Speculative](components/examples-speculative.md) | 3 |
| [Examples Speculative Simple](components/examples-speculative-simple.md) | 3 |
| [Examples SYCL](components/examples-sycl.md) | 13 |
| [Examples Test CMake](components/examples-test-cmake.md) | 6 |
| [Examples Training](components/examples-training.md) | 3 |
| [GGML Backend Scheduler And Allocation](components/ggml-backend-scheduler-and-allocation.md) | 7 |
| [GGML Build And Project Documentation](components/ggml-build-and-project-documentation.md) | 6 |
| [GGML Cann Backend](components/ggml-cann-backend.md) | 7 |
| [GGML Core Graph And Tensor](components/ggml-core-graph-and-tensor.md) | 8 |
| [GGML CPU Backend And Architecture Kernels](components/ggml-cpu-backend-and-architecture-kernels.md) | 73 |
| [GGML CUDA Attention And Position](components/ggml-cuda-attention-and-position.md) | 9 |
| [GGML CUDA General Operator Kernels 01](components/ggml-cuda-general-operator-kernels-01.md) | 75 |
| [GGML CUDA General Operator Kernels 02](components/ggml-cuda-general-operator-kernels-02.md) | 30 |
| [GGML CUDA Matmul And Quantized Dot](components/ggml-cuda-matmul-and-quantized-dot.md) | 14 |
| [GGML CUDA Quantize And Convert](components/ggml-cuda-quantize-and-convert.md) | 6 |
| [GGML CUDA Recurrent And Sequence Kernels](components/ggml-cuda-recurrent-and-sequence-kernels.md) | 16 |
| [GGML CUDA Runtime And Dispatch](components/ggml-cuda-runtime-and-dispatch.md) | 25 |
| [GGML CUDA Template Instances 01](components/ggml-cuda-template-instances-01.md) | 75 |
| [GGML CUDA Template Instances 02](components/ggml-cuda-template-instances-02.md) | 61 |
| [GGML CUDA Vendor Adapters](components/ggml-cuda-vendor-adapters.md) | 3 |
| [GGML ExecuTorch Backend](components/ggml-executorch-backend.md) | 78 |
| [GGML GGML Blas Backend](components/ggml-ggml-blas-backend.md) | 2 |
| [GGML GGML Hip Backend](components/ggml-ggml-hip-backend.md) | 1 |
| [GGML GGML Zendnn Backend](components/ggml-ggml-zendnn-backend.md) | 2 |
| [GGML Hexagon Runtime And Kernels 01](components/ggml-hexagon-runtime-and-kernels-01.md) | 75 |
| [GGML Hexagon Runtime And Kernels 02](components/ggml-hexagon-runtime-and-kernels-02.md) | 68 |
| [GGML Metal Runtime And Shaders](components/ggml-metal-runtime-and-shaders.md) | 58 |
| [GGML MUSA Backend](components/ggml-musa-backend.md) | 3 |
| [GGML OpenCL Runtime And Kernels 01](components/ggml-opencl-runtime-and-kernels-01.md) | 75 |
| [GGML OpenCL Runtime And Kernels 02](components/ggml-opencl-runtime-and-kernels-02.md) | 75 |
| [GGML OpenCL Runtime And Kernels 03](components/ggml-opencl-runtime-and-kernels-03.md) | 75 |
| [GGML OpenCL Runtime And Kernels 04](components/ggml-opencl-runtime-and-kernels-04.md) | 75 |
| [GGML OpenCL Runtime And Kernels 05](components/ggml-opencl-runtime-and-kernels-05.md) | 2 |
| [GGML OpenVINO Runtime And Operations 01](components/ggml-openvino-runtime-and-operations-01.md) | 75 |
| [GGML OpenVINO Runtime And Operations 02](components/ggml-openvino-runtime-and-operations-02.md) | 43 |
| [GGML Public Headers](components/ggml-public-headers.md) | 22 |
| [GGML Quantization Reference And Types](components/ggml-quantization-reference-and-types.md) | 2 |
| [GGML RPC Backend](components/ggml-rpc-backend.md) | 8 |
| [GGML Runtime Utilities](components/ggml-runtime-utilities.md) | 3 |
| [GGML SYCL Runtime And Kernels 01](components/ggml-sycl-runtime-and-kernels-01.md) | 75 |
| [GGML SYCL Runtime And Kernels 02](components/ggml-sycl-runtime-and-kernels-02.md) | 75 |
| [GGML SYCL Runtime And Kernels 03](components/ggml-sycl-runtime-and-kernels-03.md) | 30 |
| [GGML Virtgpu Backend](components/ggml-virtgpu-backend.md) | 42 |
| [GGML Vulkan Runtime And Shaders 01](components/ggml-vulkan-runtime-and-shaders-01.md) | 75 |
| [GGML Vulkan Runtime And Shaders 02](components/ggml-vulkan-runtime-and-shaders-02.md) | 75 |
| [GGML Vulkan Runtime And Shaders 03](components/ggml-vulkan-runtime-and-shaders-03.md) | 62 |
| [GGML WebGPU Runtime And Shaders](components/ggml-webgpu-runtime-and-shaders.md) | 63 |
| [GGML Zdnn Backend](components/ggml-zdnn-backend.md) | 16 |
| [GGUF Python Package And Tests](components/gguf-python-package-and-tests.md) | 28 |
| [Github Actions](components/github-actions.md) | 10 |
| [Github Issue Template](components/github-issue-template.md) | 7 |
| [Github Root And Shared Files](components/github-root-and-shared-files.md) | 2 |
| [Github Workflows](components/github-workflows.md) | 66 |
| [Models Chat Templates A F](components/models-chat-templates-a-f.md) | 14 |
| [Models Chat Templates G M](components/models-chat-templates-g-m.md) | 43 |
| [Models Chat Templates N S](components/models-chat-templates-n-s.md) | 20 |
| [Models Chat Templates T Z](components/models-chat-templates-t-z.md) | 7 |
| [Models Repository Metadata And Fixtures](components/models-repository-metadata-and-fixtures.md) | 1 |
| [Models Tokenizer Vocabulary Fixtures](components/models-tokenizer-vocabulary-fixtures.md) | 49 |
| [Repository Root And Governance](components/repository-root-and-governance.md) | 61 |
| [Requirements Root And Shared Files](components/requirements-root-and-shared-files.md) | 11 |
| [Scripts Apple](components/scripts-apple.md) | 5 |
| [Scripts Hip](components/scripts-hip.md) | 2 |
| [Scripts Jinja](components/scripts-jinja.md) | 2 |
| [Scripts Root And Shared Files](components/scripts-root-and-shared-files.md) | 49 |
| [Scripts Snapdragon](components/scripts-snapdragon.md) | 16 |
| [Skills Add New Model](components/skills-add-new-model.md) | 1 |
| [Skills Code Review](components/skills-code-review.md) | 1 |
| [Skills Slice Model](components/skills-slice-model.md) | 2 |
| [Skills UI Demo](components/skills-ui-demo.md) | 1 |
| [Skills Update Fusion Table](components/skills-update-fusion-table.md) | 1 |
| [Src Adapters And Finetuning](components/src-adapters-and-finetuning.md) | 2 |
| [Src Backend And Tensor Runtime](components/src-backend-and-tensor-runtime.md) | 2 |
| [Src Context Decode And Memory](components/src-context-decode-and-memory.md) | 28 |
| [Src Core API And Runtime Support](components/src-core-api-and-runtime-support.md) | 19 |
| [Src Model Graph Construction](components/src-model-graph-construction.md) | 8 |
| [Src Model Loading GGUF And Vocabulary](components/src-model-loading-gguf-and-vocabulary.md) | 6 |
| [Src Model Registry](components/src-model-registry.md) | 1 |
| [Src Models Audio And Speech](components/src-models-audio-and-speech.md) | 7 |
| [Src Models Dense Architectures A G](components/src-models-dense-architectures-a-g.md) | 37 |
| [Src Models Dense Architectures H M](components/src-models-dense-architectures-h-m.md) | 36 |
| [Src Models Dense Architectures N S](components/src-models-dense-architectures-n-s.md) | 25 |
| [Src Models Dense Architectures T Z](components/src-models-dense-architectures-t-z.md) | 4 |
| [Src Models Encoders And Embeddings](components/src-models-encoders-and-embeddings.md) | 13 |
| [Src Models Llama Qwen Deepseek Families](components/src-models-llama-qwen-deepseek-families.md) | 13 |
| [Src Models Mixture Of Experts](components/src-models-mixture-of-experts.md) | 28 |
| [Src Models Recurrent And Hybrid](components/src-models-recurrent-and-hybrid.md) | 17 |
| [Src Models Vision And Multimodal](components/src-models-vision-and-multimodal.md) | 9 |
| [Src Tokenizer Sampler And Grammar](components/src-tokenizer-sampler-and-grammar.md) | 4 |
| [Tests Backend Graph And Allocator](components/tests-backend-graph-and-allocator.md) | 10 |
| [Tests Chat Templates And Grammar](components/tests-chat-templates-and-grammar.md) | 14 |
| [Tests Core Operations And Utilities](components/tests-core-operations-and-utilities.md) | 25 |
| [Tests Fusion](components/tests-fusion.md) | 2 |
| [Tests Llama Context](components/tests-llama-context.md) | 10 |
| [Tests Model Context And Memory](components/tests-model-context-and-memory.md) | 6 |
| [Tests Multimodal](components/tests-multimodal.md) | 2 |
| [Tests Peg Parser](components/tests-peg-parser.md) | 8 |
| [Tests Quantization And Numeric Formats](components/tests-quantization-and-numeric-formats.md) | 8 |
| [Tests Sampling And Generation](components/tests-sampling-and-generation.md) | 2 |
| [Tests Snapshots](components/tests-snapshots.md) | 12 |
| [Tests Tokenizer And GGUF](components/tests-tokenizer-and-gguf.md) | 12 |
| [Tools Batched Bench](components/tools-batched-bench.md) | 4 |
| [Tools Cli](components/tools-cli.md) | 10 |
| [Tools CMakelists Txt](components/tools-cmakelists-txt.md) | 1 |
| [Tools Completion](components/tools-completion.md) | 4 |
| [Tools Connect](components/tools-connect.md) | 1 |
| [Tools Cvector Generator](components/tools-cvector-generator.md) | 8 |
| [Tools Export Lora](components/tools-export-lora.md) | 3 |
| [Tools Fit Params](components/tools-fit-params.md) | 4 |
| [Tools GGUF Split](components/tools-gguf-split.md) | 4 |
| [Tools Imatrix](components/tools-imatrix.md) | 3 |
| [Tools Llama Bench](components/tools-llama-bench.md) | 4 |
| [Tools Mtmd Audio Model Adapters](components/tools-mtmd-audio-model-adapters.md) | 9 |
| [Tools Mtmd Core And Command Line Tools](components/tools-mtmd-core-and-command-line-tools.md) | 39 |
| [Tools Mtmd Shared Model Support](components/tools-mtmd-shared-model-support.md) | 53 |
| [Tools Mtmd Tests](components/tools-mtmd-tests.md) | 4 |
| [Tools Mtmd Vision Model Adapters](components/tools-mtmd-vision-model-adapters.md) | 12 |
| [Tools Perplexity](components/tools-perplexity.md) | 4 |
| [Tools Quantize](components/tools-quantize.md) | 5 |
| [Tools Results](components/tools-results.md) | 3 |
| [Tools RPC](components/tools-rpc.md) | 3 |
| [Tools Server Benchmarks](components/tools-server-benchmarks.md) | 9 |
| [Tools Server Entry And Model Lifecycle](components/tools-server-entry-and-model-lifecycle.md) | 28 |
| [Tools Server Protocol And Routes](components/tools-server-protocol-and-routes.md) | 2 |
| [Tools Server Task And Slot Runtime](components/tools-server-task-and-slot-runtime.md) | 8 |
| [Tools Server Tests](components/tools-server-tests.md) | 45 |
| [Tools Tokenize](components/tools-tokenize.md) | 2 |
| [Tools TTS](components/tools-tts.md) | 3 |
| [Tools Tuning](components/tools-tuning.md) | 7 |
| [UI Chat Application Shell And Tooling](components/ui-chat-application-shell-and-tooling.md) | 71 |
| [UI Chat Components App Actions](components/ui-chat-components-app-actions.md) | 3 |
| [UI Chat Components App Badges](components/ui-chat-components-app-badges.md) | 3 |
| [UI Chat Components App Chat](components/ui-chat-components-app-chat.md) | 1 |
| [UI Chat Components App Chat Chatattachments](components/ui-chat-components-app-chat-chatattachments.md) | 18 |
| [UI Chat Components App Chat Chatform](components/ui-chat-components-app-chat-chatform.md) | 42 |
| [UI Chat Components App Chat Chatmessages](components/ui-chat-components-app-chat-chatmessages.md) | 57 |
| [UI Chat Components App Chat Chatscreen](components/ui-chat-components-app-chat-chatscreen.md) | 9 |
| [UI Chat Components App Chat Chattabs](components/ui-chat-components-app-chat-chattabs.md) | 3 |
| [UI Chat Components App Content](components/ui-chat-components-app-content.md) | 7 |
| [UI Chat Components App Content Markdowncontent](components/ui-chat-components-app-content-markdowncontent.md) | 25 |
| [UI Chat Components App Content Markdowneditor](components/ui-chat-components-app-content-markdowneditor.md) | 6 |
| [UI Chat Components App Dialogs](components/ui-chat-components-app-dialogs.md) | 27 |
| [UI Chat Components App Forms](components/ui-chat-components-app-forms.md) | 4 |
| [UI Chat Components App Mcp](components/ui-chat-components-app-mcp.md) | 11 |
| [UI Chat Components App Mcp Mcpresourcesbrowser](components/ui-chat-components-app-mcp-mcpresourcesbrowser.md) | 5 |
| [UI Chat Components App Mcp Mcpservercard](components/ui-chat-components-app-mcp-mcpservercard.md) | 7 |
| [UI Chat Components App Misc](components/ui-chat-components-app-misc.md) | 9 |
| [UI Chat Components App Models](components/ui-chat-components-app-models.md) | 13 |
| [UI Chat Components App Models Discover](components/ui-chat-components-app-models-discover.md) | 24 |
| [UI Chat Components App Models Modelsmanager](components/ui-chat-components-app-models-modelsmanager.md) | 16 |
| [UI Chat Components App Models Modelsselector](components/ui-chat-components-app-models-modelsselector.md) | 10 |
| [UI Chat Components App Navigation](components/ui-chat-components-app-navigation.md) | 6 |
| [UI Chat Components App Navigation Sidebarnavigation](components/ui-chat-components-app-navigation-sidebarnavigation.md) | 13 |
| [UI Chat Components App Root](components/ui-chat-components-app-root.md) | 3 |
| [UI Chat Components App Servers](components/ui-chat-components-app-servers.md) | 4 |
| [UI Chat Components App Settings](components/ui-chat-components-app-settings.md) | 8 |
| [UI Chat Components App Settings Settingschat](components/ui-chat-components-app-settings-settingschat.md) | 9 |
| [UI Chat Components App Settings Settingssheet](components/ui-chat-components-app-settings-settingssheet.md) | 2 |
| [UI Chat Components Pwa Root](components/ui-chat-components-pwa-root.md) | 3 |
| [UI Chat Lib Constants](components/ui-chat-lib-constants.md) | 77 |
| [UI Chat Lib Contexts](components/ui-chat-lib-contexts.md) | 5 |
| [UI Chat Lib Enums](components/ui-chat-lib-enums.md) | 19 |
| [UI Chat Lib Hooks](components/ui-chat-lib-hooks.md) | 30 |
| [UI Chat Lib Services](components/ui-chat-lib-services.md) | 21 |
| [UI Chat Lib Stores](components/ui-chat-lib-stores.md) | 37 |
| [UI Chat Lib Styles](components/ui-chat-lib-styles.md) | 2 |
| [UI Chat Lib Types](components/ui-chat-lib-types.md) | 18 |
| [UI Chat Lib Utils 01](components/ui-chat-lib-utils-01.md) | 75 |
| [UI Chat Lib Utils 02](components/ui-chat-lib-utils-02.md) | 26 |
| [UI Chat Lib Vendors](components/ui-chat-lib-vendors.md) | 13 |
| [UI Chat Routes And Application Shell](components/ui-chat-routes-and-application-shell.md) | 12 |
| [UI Chat Src Entry And Assets](components/ui-chat-src-entry-and-assets.md) | 8 |
| [UI Chat Tests Client 01](components/ui-chat-tests-client-01.md) | 75 |
| [UI Chat Tests Client 02](components/ui-chat-tests-client-02.md) | 23 |
| [UI Chat Tests Debug](components/ui-chat-tests-debug.md) | 1 |
| [UI Chat Tests E2e](components/ui-chat-tests-e2e.md) | 2 |
| [UI Chat Tests Stories 01](components/ui-chat-tests-stories-01.md) | 75 |
| [UI Chat Tests Stories 02](components/ui-chat-tests-stories-02.md) | 43 |
| [UI Chat Tests Unit 01](components/ui-chat-tests-unit-01.md) | 75 |
| [UI Chat Tests Unit 02](components/ui-chat-tests-unit-02.md) | 17 |
| [UI Component Library Assets](components/ui-component-library-assets.md) | 10 |
| [UI Component Library Constants](components/ui-component-library-constants.md) | 6 |
| [UI Component Library Core](components/ui-component-library-core.md) | 1 |
| [UI Component Library Enums](components/ui-component-library-enums.md) | 4 |
| [UI Component Library Models](components/ui-component-library-models.md) | 5 |
| [UI Component Library Primitives Controls](components/ui-component-library-primitives-controls.md) | 30 |
| [UI Component Library Primitives Display And Feedback](components/ui-component-library-primitives-display-and-feedback.md) | 65 |
| [UI Component Library Primitives Layout](components/ui-component-library-primitives-layout.md) | 18 |
| [UI Component Library Primitives Navigation](components/ui-component-library-primitives-navigation.md) | 5 |
| [UI Component Library Primitives Overlays](components/ui-component-library-primitives-overlays.md) | 69 |
| [UI Component Library Styles](components/ui-component-library-styles.md) | 7 |
| [UI Component Library Utils](components/ui-component-library-utils.md) | 3 |
| [UI Component Library Voice](components/ui-component-library-voice.md) | 3 |
| [UI Library Demo Package And Build](components/ui-library-demo-package-and-build.md) | 6 |
| [UI Library Demo Src](components/ui-library-demo-src.md) | 7 |
| [UI Library Harness Package And Build](components/ui-library-harness-package-and-build.md) | 8 |
| [UI Library Harness Src](components/ui-library-harness-src.md) | 9 |
| [UI Library Harness Tests](components/ui-library-harness-tests.md) | 3 |
| [UI Library Huggingface Package And Build](components/ui-library-huggingface-package-and-build.md) | 9 |
| [UI Library Huggingface Src](components/ui-library-huggingface-src.md) | 19 |
| [UI Library Huggingface Tests](components/ui-library-huggingface-tests.md) | 3 |
| [UI Library UI Package And Build](components/ui-library-ui-package-and-build.md) | 9 |
| [UI Library UI Scripts](components/ui-library-ui-scripts.md) | 4 |
| [UI Library UI Src](components/ui-library-ui-src.md) | 6 |
| [UI Library UI Static](components/ui-library-ui-static.md) | 2 |
| [UI Library UI Storybook](components/ui-library-ui-storybook.md) | 6 |
| [UI Library UI Tests](components/ui-library-ui-tests.md) | 67 |
| [UI Library Voice Package And Build](components/ui-library-voice-package-and-build.md) | 9 |
| [UI Library Voice Src](components/ui-library-voice-src.md) | 28 |
| [UI Library Voice Tests](components/ui-library-voice-tests.md) | 12 |
| [UI Project Root](components/ui-project-root.md) | 1 |
| [Vendor Cpp Httplib](components/vendor-cpp-httplib.md) | 4 |
| [Vendor Hash](components/vendor-hash.md) | 13 |
| [Vendor Miniaudio](components/vendor-miniaudio.md) | 2 |
| [Vendor Nlohmann](components/vendor-nlohmann.md) | 4 |
| [Vendor Root And Shared Files](components/vendor-root-and-shared-files.md) | 1 |
| [Vendor Sheredom](components/vendor-sheredom.md) | 2 |
| [Vendor Stb](components/vendor-stb.md) | 2 |

All component ledgers link to the local checkout and pinned GitHub source. Their counts are reconciled with git ls-files; no tracked path is omitted or assigned twice.
