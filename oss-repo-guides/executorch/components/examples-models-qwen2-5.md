# Examples / Models / Qwen2 5

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `examples/models/qwen2_5` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/qwen2_5/BUCK#L1`](../../../../OSS/executorch/examples/models/qwen2_5/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/qwen2_5/README.md#L1`](../../../../OSS/executorch/examples/models/qwen2_5/README.md#L1) | Qwen 2.5 is the latest iteration of the Qwen series of large language models (LLMs) developed by Alibaba. Supported model variations: 0.5B, 1.5B, and Coder-32B-Instruct. |
| [`examples/models/qwen2_5/__init__.py#L8`](../../../../OSS/executorch/examples/models/qwen2_5/__init__.py#L8) | Python module: Qwen2_5Model, __init__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Qwen2_5Model` (L8), `__init__` (L9). |
| [`examples/models/qwen2_5/config/0_5b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen2_5/config/0_5b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen2_5/config/1_5b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen2_5/config/1_5b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen2_5/config/coder_32b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen2_5/config/coder_32b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen2_5/config/qwen2_5_coder_xnnpack_q8da4w.yaml#L1`](../../../../OSS/executorch/examples/models/qwen2_5/config/qwen2_5_coder_xnnpack_q8da4w.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen2_5/config/qwen2_5_xnnpack_q8da4w.yaml#L1`](../../../../OSS/executorch/examples/models/qwen2_5/config/qwen2_5_xnnpack_q8da4w.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen2_5/convert_weights.py#L30`](../../../../OSS/executorch/examples/models/qwen2_5/convert_weights.py#L30) | Python module: qwen_2_5_hf_to_meta, load_checkpoint_from_safetensors, convert_weights, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `qwen_2_5_hf_to_meta` (L30), `load_checkpoint_from_safetensors` (L49), `convert_weights` (L79), `main` (L89). |
| [`examples/models/qwen2_5/targets.bzl#L4`](../../../../OSS/executorch/examples/models/qwen2_5/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |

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

**Coverage ledger:** 10 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
