# Local OSS source map

This file is the index for the code-to-theory loop across `learning/weeks/`, the original PyTorch and inference modules, and the edge roadmap. Each of the 110 original PyTorch/inference modules, 24 edge weeks, 12 project briefs, and 39 combined learning weeks now has a **Component guide loop** alongside its line-linked source walk. Each source path maps to one repository component page, and referenced component pages link back to the original readings and combined weeks.

## How to study a source walk

1. Read the linked range once for its concrete contract: inputs, owned state, output, and errors.
2. Follow one caller upward and one helper/kernel downward. Note which layer owns the decision and which layer only executes it.
3. Recreate a minimal case from the paired theory module/week and check its expected shape, numerical tolerance, or request behavior.
4. Record the invariant and nearest regression test in your study notes. For a contribution candidate, reduce the behavior to one small failing test before editing the checkout.

Local links are relative to the Markdown file and open the checked-out source under `Desktop/OSS`. `#Lx-Ly` marks the matching line range in editors that support line fragments. The companion GitHub URL is pinned to the commit below, so it stays aligned with the range even if a clone is later updated. Refresh a source walk after changing a checkout revision because source line numbers can move. Use the [component guide index](oss-repo-guides/README.md) to follow a linked file through related files, tests, and ownership boundaries, and the [cross-repository language paths](oss-repo-guides/LANGUAGE_PATHS.md) to compare patterns across repositories.

## Current checkout snapshots

| Local clone | Code focus | Commit used for the line links | Upstream | Working tree | Repo guide |
|---|---|---|---|---|---|
| [`OSS/GenieX`](../OSS/GenieX) | SDK interfaces, model manager, and QAIRT/llama.cpp plugins | `cbc93b313d6524b056d67975b8cc9f1f9977727b` | [qualcomm/GenieX](https://github.com/qualcomm/GenieX) | clean at link generation | [README](oss-repo-guides/GenieX/README.md) · [component index](oss-repo-guides/GenieX/components/INDEX.md) |
| [`OSS/Strata`](../OSS/Strata) | Inference engine, memory/cache, serving APIs, and native backends | `4560d03793482ef367294cfbd86a4df8d5679e72` | [Niko1221/Strata](https://github.com/Niko1221/Strata) | clean at link generation | [README](oss-repo-guides/Strata/README.md) · [286-component index](oss-repo-guides/Strata/components/INDEX.md) |
| [`OSS/basalt`](../OSS/basalt) | C++/CUDA inference engine and low-level serving/runtime design | `e284ecf934c622ba1c358f820cf3c6dba272a3b5` | [jesdga95/basalt](https://github.com/jesdga95/basalt) | clean at link generation | [README](oss-repo-guides/basalt/README.md) · [140-component index](oss-repo-guides/basalt/components/INDEX.md) |
| [`OSS/executorch`](../OSS/executorch) | Export/lowering, portable runtime, and Qualcomm backend | `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` | [pytorch/executorch](https://github.com/pytorch/executorch) | clean at link generation | [README](oss-repo-guides/executorch/README.md) · [474-component index](oss-repo-guides/executorch/components/INDEX.md) |
| [`OSS/llama.cpp`](../OSS/llama.cpp) | Runtime and GGML tensor, quantization, CPU, and CUDA backends | `786da85942d22520a5384a7a8f447422a6b4994e` | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | clean at link generation | [README](oss-repo-guides/llama.cpp/README.md) · [component list](oss-repo-guides/llama.cpp/README.md#component-index) |
| [`OSS/pytorch`](../OSS/pytorch) | Framework, ATen, c10, export, compiler, and distributed stack | `ec57b6910b07c180a33fc6ad614effe5e9772ffd` | [pytorch/pytorch](https://github.com/pytorch/pytorch) | clean at link generation | [README and 102 component guides](oss-repo-guides/pytorch/README.md) |
| [`OSS/sglang`](../OSS/sglang) | Runtime, scheduler, RadixAttention cache, models, and speculative paths | `0d311f2508d8cbdb1d5f9b804a1f39310264f5d1` | [sgl-project/sglang](https://github.com/sgl-project/sglang) | clean at link generation | [README](oss-repo-guides/sglang/README.md) · [component index](oss-repo-guides/sglang/components/README.md) |
| [`OSS/transformers`](../OSS/transformers) | Model, configuration, tokenizer, processor, and generation implementations | `e5bbd1d6fe33295fa200d34dabfbc20579d249cf` | [huggingface/transformers](https://github.com/huggingface/transformers) | clean at link generation | [README](oss-repo-guides/transformers/README.md) · [682-component index](oss-repo-guides/transformers/components/INDEX.md) |
| [`OSS/vllm`](../OSS/vllm) | Serving engine, scheduler, KV manager, model layers, kernels, and tools | `d9c167204953cfa654e512b96453524f756e64e6` | [vllm-project/vllm](https://github.com/vllm-project/vllm) | clean at link generation | [README](oss-repo-guides/vllm/README.md) · [component index](oss-repo-guides/vllm/components/INDEX.md) |

## Curriculum routes

| Theory route | Code route |
|---|---|
| [PyTorch systems and deployment modules](originals/pytorch-systems-and-deployment-curriculum/README.md) | `pytorch` for Tensor/autograd, ATen dispatch, operators, compiler, export, and distributed internals; `executorch` for mobile lowering/runtime; `vllm` for the serving-runtime bridge; `transformers` for the multimodal model example. |
| [Inference engineering modules](originals/inference-engineering-curriculum/README.md) | `vllm` for paged KV, scheduling, quantization, model execution, and Triton/CUTLASS paths; `sglang` for RadixAttention, batching, and speculative work; `llama.cpp`/GGML for GGUF, CPU/CUDA execution, and compact quantized kernels; `Strata` and `Basalt` for split prefill/decode, batched sessions, and tensor-parallel comparison; `pytorch` for CUDA stream and dispatcher boundaries. |
| [Edge inference roadmap](originals/edge-inference-roadmap/README.md) | `llama.cpp` for C++/GGML and Android/JNI; `executorch` for export, portable runtime, and Qualcomm delegation; `GenieX` for plugin interfaces, model lifecycle, and device-specific QAIRT/llama.cpp implementations. |
| [39-week learning path](README.md) | Every weekly plan lists its direct source-code entries and inherited component routes for the assigned original readings. |

## Boundaries to keep in mind

The checked-out `pytorch` repository owns the framework/operator/compiler/export contracts; companion projects may own the model recipes or deployment runtime. ExecuTorch and GenieX are separate repositories even where they consume PyTorch exports. vLLM, SGLang, and llama.cpp implement different serving/runtime architectures, so compare equivalent responsibilities rather than assuming their classes or scheduling policies map one-to-one. Backend availability and kernel dispatch remain device/configuration dependent; the cited source shows a path in this checkout, not a promise that a local GPU or phone can execute it.
