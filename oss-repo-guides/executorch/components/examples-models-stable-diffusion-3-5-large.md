# Examples / Models / Stable Diffusion 3 5 Large

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 3

## Component responsibility

This study unit covers `examples/models/stable_diffusion_3_5_large` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/stable_diffusion_3_5_large/__init__.py#L1`](../../../../OSS/executorch/examples/models/stable_diffusion_3_5_large/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/stable_diffusion_3_5_large/export_sd3_5_large.py#L51`](../../../../OSS/executorch/examples/models/stable_diffusion_3_5_large/export_sd3_5_large.py#L51) | Parse a dtype string into a torch.dtype. **Symbols:** `parse_dtype` (L51), `dtype_name` (L62), `parse_component` (L70), `build_export_command` (L81), `is_valid_export_file` (L116), `latent_size_attempts` (L121), `remove_invalid_export_file` (L144), `run_component_export_subprocess` (L151). |
| [`examples/models/stable_diffusion_3_5_large/model.py#L22`](../../../../OSS/executorch/examples/models/stable_diffusion_3_5_large/model.py#L22) | Stable Diffusion component names used by this exporter. **Symbols:** `_subfolder_for_model_repo` (L22), `_optional_subfolder_kwargs` (L28), `StableDiffusionComponent` (L32), `SD3CLIPTextEncoderWrapper` (L42), `__init__` (L45), `forward` (L50), `SD3T5TextEncoderWrapper` (L59), `__init__` (L62). |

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

**Coverage ledger:** 3 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
