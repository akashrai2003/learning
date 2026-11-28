# Examples / Models / Qwen3

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `examples/models/qwen3` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/qwen3/BUCK#L1`](../../../../OSS/executorch/examples/models/qwen3/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/qwen3/README.md#L1`](../../../../OSS/executorch/examples/models/qwen3/README.md#L1) | Qwen 3 is a family of large language models (LLMs) developed by Alibaba. Edge-sized Qwen 3 variants (0.6B, 1.7B, and 4B) are supported by this example. |
| [`examples/models/qwen3/__init__.py#L8`](../../../../OSS/executorch/examples/models/qwen3/__init__.py#L8) | Python module: Qwen3Model, __init__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Qwen3Model` (L8), `__init__` (L9). |
| [`examples/models/qwen3/config/0_6b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen3/config/0_6b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3/config/1_7b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen3/config/1_7b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3/config/4b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen3/config/4b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3/config/qwen3_multimethod.yaml#L1`](../../../../OSS/executorch/examples/models/qwen3/config/qwen3_multimethod.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3/config/qwen3_xnnpack_lora.yaml#L1`](../../../../OSS/executorch/examples/models/qwen3/config/qwen3_xnnpack_lora.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3/config/qwen3_xnnpack_q8da4w.yaml#L1`](../../../../OSS/executorch/examples/models/qwen3/config/qwen3_xnnpack_q8da4w.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3/convert_weights.py#L38`](../../../../OSS/executorch/examples/models/qwen3/convert_weights.py#L38) | Convert a state dict from torchtune's format to Meta's format. This function **Symbols:** `qwen_3_tune_to_meta` (L38), `load_checkpoint_from_safetensors` (L66), `load_checkpoint` (L95), `convert_weights` (L116), `main` (L126). |
| [`examples/models/qwen3/targets.bzl#L4`](../../../../OSS/executorch/examples/models/qwen3/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
