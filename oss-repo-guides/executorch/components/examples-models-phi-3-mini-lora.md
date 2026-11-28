# Examples / Models / Phi 3 Mini Lora

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `examples/models/phi-3-mini-lora` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/phi-3-mini-lora/BUCK#L1`](../../../../OSS/executorch/examples/models/phi-3-mini-lora/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/phi-3-mini-lora/README.md#L1`](../../../../OSS/executorch/examples/models/phi-3-mini-lora/README.md#L1) | In this example, we showcase how to export a model ([phi-3-mini](https://github.com/pytorch/executorch/tree/main/examples/models/phi-3-mini)) appended with LoRA layers to ExecuTorch. The model is exported to ExecuTorch f |
| [`examples/models/phi-3-mini-lora/export_model.py#L19`](../../../../OSS/executorch/examples/models/phi-3-mini-lora/export_model.py#L19) | The model being trained should return the loss from forward(). This **Symbols:** `TrainingModule` (L19), `wraps` (L22), `__init__` (L26), `forward` (L31), `export_phi3_mini_lora` (L41), `export_phi3_mini_lora_training` (L76), `run_phi3_mini_lora` (L118), `main` (L127). |
| [`examples/models/phi-3-mini-lora/install_requirements.sh#L1`](../../../../OSS/executorch/examples/models/phi-3-mini-lora/install_requirements.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 4 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
