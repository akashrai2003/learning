# Examples / Models / Lfm2

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 15

## Component responsibility

This study unit covers `examples/models/lfm2` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/lfm2/BUCK#L1`](../../../../OSS/executorch/examples/models/lfm2/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/lfm2/README.md#L1`](../../../../OSS/executorch/examples/models/lfm2/README.md#L1) | [LFM2](https://huggingface.co/collections/LiquidAI/lfm2-686d721927015b2ad73eaa38) is a new generation of hybrid models developed by [Liquid AI](https://www.liquid.ai/) and available in 3 variants - 350M, 700M, 1.2B. |
| [`examples/models/lfm2/__init__.py#L1`](../../../../OSS/executorch/examples/models/lfm2/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/lfm2/config/lfm2_1_2b_config.json#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_1_2b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_350m_config.json#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_350m_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_5_1_2b_config.json#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_5_1_2b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_5_350m_config.json#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_5_350m_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_700m_config.json#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_700m_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_coreml_fp32.yaml#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_coreml_fp32.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_mlx_4w.yaml#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_mlx_4w.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_xnnpack_fp32.yaml#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_xnnpack_fp32.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/config/lfm2_xnnpack_q8da4w.yaml#L1`](../../../../OSS/executorch/examples/models/lfm2/config/lfm2_xnnpack_q8da4w.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/lfm2/convert_weights.py#L24`](../../../../OSS/executorch/examples/models/lfm2/convert_weights.py#L24) | Convert a state dict from LFM2 HF format to Meta's format. This function **Symbols:** `lfm_2_to_meta` (L24), `load_checkpoint` (L62), `convert_weights` (L68), `main` (L78). |
| [`examples/models/lfm2/short_conv.py#L11`](../../../../OSS/executorch/examples/models/lfm2/short_conv.py#L11) | Python module: ShortConv, __init__, forward, _maybe_reset_state, reset_cache, ShortConvBlock. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ShortConv` (L11), `__init__` (L12), `forward` (L51), `_maybe_reset_state` (L88), `reset_cache` (L96), `ShortConvBlock` (L100), `__init__` (L101), `forward` (L110). |
| [`examples/models/lfm2/test_lfm2_5_mlx.py#L14`](../../../../OSS/executorch/examples/models/lfm2/test_lfm2_5_mlx.py#L14) | Test/support file: _load_json_config, test_lfm2_5_models_are_registered, test_lfm2_5_architecture_configs_match_expected_shapes, test_lfm2_mlx_config_enables_mlx_backend. Read the fixture, assertion and implementation contract together. **Symbols:** `_load_json_config` (L14), `test_lfm2_5_models_are_registered` (L19), `test_lfm2_5_architecture_configs_match_expected_shapes` (L28), `test_lfm2_mlx_config_enables_mlx_backend` (L59). |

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

**Coverage ledger:** 15 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
