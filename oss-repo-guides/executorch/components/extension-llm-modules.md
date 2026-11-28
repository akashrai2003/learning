# Extension / Llm / Modules

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 14

## Component responsibility

This study unit covers `extension/llm/modules` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/llm/modules/BUCK#L1`](../../../../OSS/executorch/extension/llm/modules/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/modules/README.md#L1`](../../../../OSS/executorch/extension/llm/modules/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`extension/llm/modules/__init__.py#L1`](../../../../OSS/executorch/extension/llm/modules/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`extension/llm/modules/_position_embeddings.py#L26`](../../../../OSS/executorch/extension/llm/modules/_position_embeddings.py#L26) | Positional embedding for tiles, different for every tile, same for every token within a tile. **Symbols:** `TilePositionalEmbedding` (L26), `__init__` (L38), `_load_state_dict_hook` (L58), `_resize_position_embedding` (L131), `forward` (L166), `TiledTokenPositionalEmbedding` (L214), `__init__` (L238), `_load_state_dict_hook` (L268). |
| [`extension/llm/modules/attention.py#L22`](../../../../OSS/executorch/extension/llm/modules/attention.py#L22) | NOTE: copied from Torchtune's mha.py. Should be mostly 1:1 except **Symbols:** `MultiHeadAttention` (L22), `__init__` (L91), `setup_cache` (L165), `reset_cache` (L193), `forward` (L201), `calculate_kv` (L267), `true_fn` (L287), `false_fn` (L291). |
| [`extension/llm/modules/kv_cache.py#L13`](../../../../OSS/executorch/extension/llm/modules/kv_cache.py#L13) | An export-friendly KVCache implementation adopted from torchtune KVCache: **Symbols:** `KVCache` (L13), `__init__` (L29), `update` (L66), `clone` (L134). |
| [`extension/llm/modules/test/__init__.py`](../../../../OSS/executorch/extension/llm/modules/test/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`extension/llm/modules/test/test_attention.py#L26`](../../../../OSS/executorch/extension/llm/modules/test/test_attention.py#L26) | Test/support file: AttentionTest, setUp, test_attention_eager, test_attention_export, test_attention_aoti. Read the fixture, assertion and implementation contract together. **Symbols:** `AttentionTest` (L26), `setUp` (L27), `test_attention_eager` (L117), `test_attention_export` (L154), `test_attention_aoti` (L176), `test_attention_executorch` (L201), `test_attention_torch_cond_eager` (L234), `test_attention_torch_cond_export` (L257). |
| [`extension/llm/modules/test/test_kv_cache.py#L27`](../../../../OSS/executorch/extension/llm/modules/test/test_kv_cache.py#L27) | Test/support file: generate_cache_inputs, KVCacheTest, setUp, _test_kv_cache, export_kv_cache. Read the fixture, assertion and implementation contract together. **Symbols:** `generate_cache_inputs` (L27), `KVCacheTest` (L44), `setUp` (L45), `_test_kv_cache` (L68), `export_kv_cache` (L112), `EtCacheWrapper` (L117), `__init__` (L118), `forward` (L122). |
| [`extension/llm/modules/test/test_position_embeddings.py#L28`](../../../../OSS/executorch/extension/llm/modules/test/test_position_embeddings.py#L28) | Test/support file: TilePositionalEmbeddingTest, setUp, test_tile_positional_embedding_smoke, test_tile_positional_embedding_export, test_tile_positional_embedding_aoti. Read the fixture, assertion and implementation contract together. **Symbols:** `TilePositionalEmbeddingTest` (L28), `setUp` (L29), `test_tile_positional_embedding_smoke` (L45), `test_tile_positional_embedding_export` (L51), `test_tile_positional_embedding_aoti` (L67), `test_tile_positional_embedding_et` (L86), `test_replace_tile_positional_embedding` (L114), `Module` (L115). |
| [`extension/llm/modules/test/test_turboquant_kv_cache.py#L35`](../../../../OSS/executorch/extension/llm/modules/test/test_turboquant_kv_cache.py#L35) | Test/support file: _roundtrip_cosine, TestCacheUpdate, test_roundtrip_quality, test_output_shapes, test_bf16_input. Read the fixture, assertion and implementation contract together. **Symbols:** `_roundtrip_cosine` (L35), `TestCacheUpdate` (L60), `test_roundtrip_quality` (L63), `test_output_shapes` (L70), `test_bf16_input` (L81), `test_state_accumulates` (L88), `test_head_dim_256` (L105), `TestNibblePacking` (L114). |
| [`extension/llm/modules/turboquant/__init__.py#L1`](../../../../OSS/executorch/extension/llm/modules/turboquant/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`extension/llm/modules/turboquant/codebook.py#L30`](../../../../OSS/executorch/extension/llm/modules/turboquant/codebook.py#L30) | Lloyd-Max optimal scalar quantizer and random rotation matrix for TurboQuant. **Symbols:** `solve_lloyd_max` (L30), `_solve_lloyd_max_cached` (L56), `pdf` (L72), `generate_rotation_matrix` (L109). |
| [`extension/llm/modules/turboquant/kv_cache.py#L40`](../../../../OSS/executorch/extension/llm/modules/turboquant/kv_cache.py#L40) | TurboQuant KV cache compression for torch.export(strict=True). **Symbols:** `TurboQuantKVCache` (L40), `__init__` (L61), `_compress` (L101), `_decompress` (L123), `forward` (L143), `update` (L146). |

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

**Coverage ledger:** 14 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
