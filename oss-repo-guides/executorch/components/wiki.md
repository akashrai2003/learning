# .Wiki

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 28

## Component responsibility

This study unit covers `.wiki` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`.wiki/README.md#L1`](../../../../OSS/executorch/.wiki/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/backends/arm/overview.md#L1`](../../../../OSS/executorch/.wiki/backends/arm/overview.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/backends/cadence/overview.md#L1`](../../../../OSS/executorch/.wiki/backends/cadence/overview.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/backends/coreml/overview.md#L1`](../../../../OSS/executorch/.wiki/backends/coreml/overview.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/backends/qnn/debugging.md#L1`](../../../../OSS/executorch/.wiki/backends/qnn/debugging.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/backends/qnn/known-issues.md#L1`](../../../../OSS/executorch/.wiki/backends/qnn/known-issues.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/backends/qnn/overview.md#L1`](../../../../OSS/executorch/.wiki/backends/qnn/overview.md#L1) | python examples/qualcomm/oss_scripts/llama/llama.py \ |
| [`.wiki/backends/qnn/quantization.md#L1`](../../../../OSS/executorch/.wiki/backends/qnn/quantization.md#L1) | Conv2d weights typically have large variance across channels. Per-channel quantization is critical for maintaining accuracy. [Source: #15954] |
| [`.wiki/backends/qnn/soc-compatibility.md#L64`](../../../../OSS/executorch/.wiki/backends/qnn/soc-compatibility.md#L64) | Block-wise 4-bit quantization (`use_16a4w_block`) requires V73+. On V68, use per-channel `use_16a8w` instead. [Source: #15410] **Symbols:** `Qwen3_0_6B_V68` (L64), `annotate_for_v68` (L84). |
| [`.wiki/backends/vulkan/known-issues.md#L1`](../../../../OSS/executorch/.wiki/backends/vulkan/known-issues.md#L1) | for n in range(1, num_layers + 1): |
| [`.wiki/backends/vulkan/overview.md#L1`](../../../../OSS/executorch/.wiki/backends/vulkan/overview.md#L1) | partitioner=[VulkanPartitioner(), XnnpackPartitioner()] |
| [`.wiki/backends/xnnpack/known-issues.md#L1`](../../../../OSS/executorch/.wiki/backends/xnnpack/known-issues.md#L1) | torch::executorch::threadpool::get_threadpool()->set_num_threads(4); |
| [`.wiki/backends/xnnpack/overview.md#L1`](../../../../OSS/executorch/.wiki/backends/xnnpack/overview.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/export/common-pitfalls.md#L1`](../../../../OSS/executorch/.wiki/export/common-pitfalls.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/export/model-specific.md#L104`](../../../../OSS/executorch/.wiki/export/model-specific.md#L104) | class ModelWrapper(torch.nn.Module): **Symbols:** `ModelWrapper` (L104), `forward` (L105), `ModelWrapper` (L109), `forward` (L110). |
| [`.wiki/index.md#L1`](../../../../OSS/executorch/.wiki/index.md#L1) | - [Overview](backends/qnn/overview.md) — Architecture, delegation flow, supported hardware |
| [`.wiki/quantization/debugging.md#L1`](../../../../OSS/executorch/.wiki/quantization/debugging.md#L1) | python examples/qualcomm/oss_scripts/llama/llama.py \ |
| [`.wiki/quantization/recipes.md#L44`](../../../../OSS/executorch/.wiki/quantization/recipes.md#L44) | exported_program = torch.export.export(model, example_inputs) **Symbols:** `SingleLayerGRU` (L44), `__init__` (L45), `forward` (L50). |
| [`.wiki/rules/arm-backend.md#L1`](../../../../OSS/executorch/.wiki/rules/arm-backend.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/rules/coreml-backend.md#L1`](../../../../OSS/executorch/.wiki/rules/coreml-backend.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/rules/model-export.md#L1`](../../../../OSS/executorch/.wiki/rules/model-export.md#L1) | - Always use `to_edge_transform_and_lower()`, never the older `to_edge()` + `to_backend()` pipeline [#10297] |
| [`.wiki/rules/qnn-backend.md#L1`](../../../../OSS/executorch/.wiki/rules/qnn-backend.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/rules/quantization.md#L1`](../../../../OSS/executorch/.wiki/rules/quantization.md#L1) | - Always use PT2E quantization: `prepare_pt2e` -> calibrate -> `convert_pt2e` [#1141] |
| [`.wiki/rules/vulkan-backend.md#L1`](../../../../OSS/executorch/.wiki/rules/vulkan-backend.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/rules/xnnpack-backend.md#L1`](../../../../OSS/executorch/.wiki/rules/xnnpack-backend.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.wiki/troubleshooting/build-failures.md#L1`](../../../../OSS/executorch/.wiki/troubleshooting/build-failures.md#L1) | conda create -n executorch python=3.10 |
| [`.wiki/troubleshooting/performance.md#L1`](../../../../OSS/executorch/.wiki/troubleshooting/performance.md#L1) | perf record -g -F 99 ./my_executorch_app |
| [`.wiki/troubleshooting/runtime-errors.md#L1`](../../../../OSS/executorch/.wiki/troubleshooting/runtime-errors.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |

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

**Coverage ledger:** 28 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
