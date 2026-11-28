# Cross-repository language and boundary paths

Use these routes to learn how Python and C++/CUDA code is structured across the repositories, then follow a single behavior from the public API into its runtime, kernels, tests, and deployment surface. Every repository link opens its architecture guide; the adjacent component links explain the grouped files for that step.

## Production Python path

| Step | Study route | What to trace |
|---|---|---|
| 1. Framework foundations | [PyTorch phases 1–6 and component library](pytorch/README.md#phase-1-python-import-and-the-native-extension-boundary) · [PyTorch component guide library](pytorch/README.md#component-guide-library) | Python import/bootstrap, Tensor wrappers, data model, dispatcher entry, and how Python calls reach native implementations. Follow the public API into tests and C++ bindings. |
| 2. Model APIs | [Transformers repository route](transformers/README.md) · [component index](transformers/components/INDEX.md) · [generation component](transformers/components/src-transformers-generation.md) | Auto config/model selection, model loading, cache objects, generation inputs/outputs, optional processor/tokenizer behavior, and compatibility promises across model families. |
| 3. High-throughput serving | [vLLM architecture](vllm/README.md) · [component index](vllm/components/INDEX.md) · [engine component](vllm/components/vllm-v1-engine.md) · [attention component](vllm/components/vllm-v1-attention.md) | Async request admission, engine-core handoff, scheduling, KV block ownership, model execution, and where Python dispatches to compiled kernels. |
| 4. Prefix-aware runtime | [SGLang architecture](sglang/README.md) · [component index](sglang/components/README.md) · [scheduler and model execution](sglang/components/srt-managers.md) · [KV memory](sglang/components/srt-mem-cache-kv.md) | Request state, continuous batching, radix-tree cache reuse, model-worker boundaries, and the tests that protect reuse and scheduling invariants. |
| 5. Embedded Python API | [GenieX architecture](GenieX/README.md) · [Python model/tokenizer API](GenieX/components/python-public-model-and-tokenizer-api.md) · [ctypes loader and ABI](GenieX/components/python-ctypes-loader-and-abi.md) · [SDK dispatch](GenieX/components/sdk-llm-vlm-dispatch.md) | `from_pretrained` policy, source/cache resolution, callback lifetime, ABI structures, opaque native handles, and plugin dispatch. Compare how the same Python concepts change at an embedded-device boundary. |

At each step, write down the public input, the object that owns state, the next call boundary, the error/cleanup path, and the nearest test. Then compare one decision across frameworks and serving runtimes instead of treating similarly named APIs as equivalent.

## C++ and CUDA path

| Step | Study route | What to trace |
|---|---|---|
| 1. Framework native boundary | [PyTorch phases 2–4 and 7](pytorch/README.md#phase-2-tensor-values-metadata-storage-and-nnmodule) · [ATen/C++ component guides](pytorch/README.md#component-guide-library) | Tensor storage and strides, operator schemas, dispatcher keys, CPU/CUDA implementations, generated registrations, streams, and the tests that establish numerical behavior. |
| 2. Compact inference runtime | [llama.cpp staged traversal](llama.cpp/README.md#staged-traversal) · [component index](llama.cpp/README.md#component-index) · [GGML graph/tensor](llama.cpp/components/ggml-core-graph-and-tensor.md) · [CUDA dispatch](llama.cpp/components/ggml-cuda-runtime-and-dispatch.md) · [model execution](llama.cpp/components/src-context-decode-and-memory.md) | C ABI and GGML graph contracts, GGUF/model loading, backend placement, CPU/GPU dispatch, quantized storage, asynchronous execution, and context/KV lifetime. |
| 3. Portable deployment | [ExecuTorch traversal](executorch/README.md) · [component index](executorch/components/INDEX.md) · [EXIR program](executorch/components/exir-program.md) · [runtime executor](executorch/components/runtime-executor.md) · [Qualcomm runtime](executorch/components/backends-qualcomm-runtime.md) | How exported programs lower into an edge runtime, how methods/tensors are owned, how delegates partition work, and which backend/runtime contract consumes each op. |
| 4. Serving kernels | [vLLM architecture](vllm/README.md) · [component index](vllm/components/INDEX.md) · [CUDA attention code](vllm/components/csrc-attention.md) · [CUTLASS extensions](vllm/components/csrc-cutlass-extensions.md) | Python operator wrappers, dtype/shape dispatch, kernel launch contracts, workspace/stream behavior, and parity/performance tests. |
| 5. C++ inference engine | [Basalt traversal](basalt/README.md) · [component index](basalt/components/INDEX.md) · [CUDA kernels](basalt/components/src-kernels-cuda.md) · [model runtime](basalt/components/src-models.md) | Session lifetime, model loading, batched decode, graph capture, memory placement, kernel specialization, and the separation between server policy and model math. |
| 6. Multi-language desktop runtime | [Strata traversal](Strata/README.md) · [component index](Strata/components/INDEX.md) · [generation and batching](Strata/components/engine-generation-program-and-batching.md) · [tensor parallelism](Strata/components/engine-tensor-parallel.md) · [CUDA kernels](Strata/components/engine-kernels-cuda-implementations.md) | Python request APIs, C++ engine state, CUDA/HIP backend selection, tensor-parallel communication, cancellation, and the Host/Control process boundaries around a resident model. |
| 7. Plugin and ABI boundary | [GenieX traversal](GenieX/README.md) · [SDK interfaces](GenieX/components/sdk-plugin-interfaces.md) · [registry and loader](GenieX/components/sdk-plugin-registry-and-loader.md) · [llama.cpp plugin](GenieX/components/llama-plugin-llm-generation.md) | C-compatible declarations, C++ virtual interfaces, dynamic-library lifetime, backend ownership, device policy, and why a plugin must be destroyed before its library unloads. |

For every kernel, trace **public API → typed operation or graph node → support/placement predicate → backend wrapper → kernel launch → synchronization/result → parity or numerical test**. Record shapes, strides, dtype, architecture assumptions, fallback behavior, and stream ownership before comparing implementations.

## Contribution study loop

1. Pick a component page reached from one of the routes above and read its entire assigned-file ledger in dependency order.
2. Follow one linked source slice to its caller, helper/kernel, and nearest test. Record each ownership and error boundary.
3. Compare the same responsibility in another repository and list the different invariants rather than copying class names or policy assumptions.
4. Turn one observation into a small contribution hypothesis: the invariant to change, the regression case that would expose a break, the relevant build target, and the affected backends.
5. Keep the source checkout at the recorded commit while studying. Refresh source line links and component assignments whenever the repository revision changes.
