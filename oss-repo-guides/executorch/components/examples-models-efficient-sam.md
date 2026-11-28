# Examples / Models / Efficient Sam

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `examples/models/efficient_sam` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/efficient_sam/README.md#L1`](../../../../OSS/executorch/examples/models/efficient_sam/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/models/efficient_sam/__init__.py#L1`](../../../../OSS/executorch/examples/models/efficient_sam/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/efficient_sam/efficient_sam_core/LICENSE.txt#L1`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/LICENSE.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/efficient_sam/efficient_sam_core/build_efficient_sam.py#L12`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/build_efficient_sam.py#L12) | Python module: build_efficient_sam_vitt, build_efficient_sam_vits. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `build_efficient_sam_vitt` (L12), `build_efficient_sam_vits` (L20). |
| [`examples/models/efficient_sam/efficient_sam_core/efficient_sam.py#L21`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/efficient_sam.py#L21) | Python module: EfficientSam, __init__, predict_masks, get_rescaled_pts, get_image_embeddings, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `EfficientSam` (L21), `__init__` (L25), `predict_masks` (L62), `get_rescaled_pts` (L157), `get_image_embeddings` (L176), `forward` (L191), `preprocess` (L226), `build_efficient_sam` (L240). |
| [`examples/models/efficient_sam/efficient_sam_core/efficient_sam_decoder.py#L18`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/efficient_sam_decoder.py#L18) | Positional encoding using random spatial frequencies. **Symbols:** `PromptEncoder` (L18), `__init__` (L19), `get_dense_pe` (L45), `_embed_points` (L56), `forward` (L87), `PositionEmbeddingRandom` (L108), `__init__` (L113), `_pe_encoding` (L119). |
| [`examples/models/efficient_sam/efficient_sam_core/efficient_sam_encoder.py#L17`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/efficient_sam_encoder.py#L17) | 2D Image to Patch Embedding **Symbols:** `LayerNorm2d` (L17), `__init__` (L18), `forward` (L24), `PatchEmbed` (L32), `__init__` (L35), `forward` (L51), `Attention` (L57), `__init__` (L58). |
| [`examples/models/efficient_sam/efficient_sam_core/mlp.py#L10`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/mlp.py#L10) | Python module: MLPBlock, __init__, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `MLPBlock` (L10), `__init__` (L11), `forward` (L28). |
| [`examples/models/efficient_sam/efficient_sam_core/two_way_transformer.py#L12`](../../../../OSS/executorch/examples/models/efficient_sam/efficient_sam_core/two_way_transformer.py#L12) | An attention layer that allows for downscaling the size of the embedding **Symbols:** `TwoWayTransformer` (L12), `__init__` (L13), `forward` (L61), `TwoWayAttentionBlock` (L108), `__init__` (L109), `forward` (L162), `AttentionForTwoWayAttentionBlock` (L194), `__init__` (L200). |
| [`examples/models/efficient_sam/model.py#L16`](../../../../OSS/executorch/examples/models/efficient_sam/model.py#L16) | Python module: EfficientSAM, __init__, get_eager_model, get_example_inputs. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `EfficientSAM` (L16), `__init__` (L17), `get_eager_model` (L20), `get_example_inputs` (L26). |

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
