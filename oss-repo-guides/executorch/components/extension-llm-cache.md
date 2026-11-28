# Extension / Llm / Cache

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 20

## Component responsibility

This study unit covers `extension/llm/cache` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/llm/cache/BUCK#L1`](../../../../OSS/executorch/extension/llm/cache/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/cache/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/llm/cache/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/cache/README.md#L71`](../../../../OSS/executorch/extension/llm/cache/README.md#L71) | Documentation contract or workflow; connect its guidance to the implementation, example and test. **Symbols:** `MLXCellCache` (L71). |
| [`extension/llm/cache/__init__.py`](../../../../OSS/executorch/extension/llm/cache/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`extension/llm/cache/cache.h#L60`](../../../../OSS/executorch/extension/llm/cache/cache.h#L60) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L60), `ET_EXPERIMENTAL` (L60), `ET_EXPERIMENTAL` (L78), `ET_EXPERIMENTAL` (L78), `ET_EXPERIMENTAL` (L87), `ET_EXPERIMENTAL` (L87), `ET_EXPERIMENTAL` (L100), `ET_EXPERIMENTAL` (L100). |
| [`extension/llm/cache/cache_registry.cpp#L1`](../../../../OSS/executorch/extension/llm/cache/cache_registry.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/cache/cache_registry.h#L47`](../../../../OSS/executorch/extension/llm/cache/cache_registry.h#L47) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L47), `ET_EXPERIMENTAL` (L47), `ET_EXPERIMENTAL` (L87), `ET_EXPERIMENTAL` (L87), `ET_EXPERIMENTAL` (L122), `ET_EXPERIMENTAL` (L122). |
| [`extension/llm/cache/cell_cache.cpp#L1`](../../../../OSS/executorch/extension/llm/cache/cell_cache.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/cache/cell_cache.h#L32`](../../../../OSS/executorch/extension/llm/cache/cell_cache.h#L32) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, SeqInfo. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L32), `ET_EXPERIMENTAL` (L52), `ET_EXPERIMENTAL` (L52), `ET_EXPERIMENTAL` (L61), `ET_EXPERIMENTAL` (L61), `SeqInfo` (L115). |
| [`extension/llm/cache/hf_attention.py#L22`](../../../../OSS/executorch/extension/llm/cache/hf_attention.py#L22) | Hugging Face attention over the off-graph KV cache, for any backend. **Symbols:** `_cache_id` (L22), `offgraph_attention_forward` (L39), `sdpa_mask_passthrough` (L77), `register_offgraph_attention` (L95). |
| [`extension/llm/cache/reference_cache.py#L41`](../../../../OSS/executorch/extension/llm/cache/reference_cache.py#L41) | Eager reference (oracle) KV cache behind ``kvcache::update_and_attend``. **Symbols:** `CacheSizing` (L41), `MaskKind` (L46), `AttendSpec` (L53), `LayerKind` (L68), `LayerPolicy` (L74), `__post_init__` (L80), `flat` (L87), `ring` (L91). |
| [`extension/llm/cache/sequence_cache.h#L35`](../../../../OSS/executorch/extension/llm/cache/sequence_cache.h#L35) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L35), `ET_EXPERIMENTAL` (L43), `ET_EXPERIMENTAL` (L54), `ET_EXPERIMENTAL` (L54), `ET_EXPERIMENTAL` (L67), `ET_EXPERIMENTAL` (L67), `ET_EXPERIMENTAL` (L79), `ET_EXPERIMENTAL` (L79). |
| [`extension/llm/cache/targets.bzl#L3`](../../../../OSS/executorch/extension/llm/cache/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/llm/cache/test/BUCK#L1`](../../../../OSS/executorch/extension/llm/cache/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/llm/cache/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/llm/cache/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/llm/cache/test/cache_test.cpp#L69`](../../../../OSS/executorch/extension/llm/cache/test/cache_test.cpp#L69) | Test/support file: UnsupportedFace, CacheTest, CacheTest, SeqTokens, StepArgs. Read the fixture, assertion and implementation contract together. **Symbols:** `UnsupportedFace` (L69), `CacheTest` (L76), `CacheTest` (L76), `SeqTokens` (L410), `StepArgs` (L417), `Cells` (L437). |
| [`extension/llm/cache/test/sequence_clone_attention_test.cpp#L48`](../../../../OSS/executorch/extension/llm/cache/test/sequence_clone_attention_test.cpp#L48) | Test/support file: Slot, Sequence, AttentionCache, AttentionCache, SequenceCloneAttentionTest. Read the fixture, assertion and implementation contract together. **Symbols:** `Slot` (L48), `Sequence` (L54), `AttentionCache` (L67), `AttentionCache` (L67), `SequenceCloneAttentionTest` (L264), `SequenceCloneAttentionTest` (L264). |
| [`extension/llm/cache/test/targets.bzl#L3`](../../../../OSS/executorch/extension/llm/cache/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`extension/llm/cache/test_update_and_attend.py#L28`](../../../../OSS/executorch/extension/llm/cache/test_update_and_attend.py#L28) | Test/support file: TinyAttentionModel, __init__, _proj, forward, reference_forward. Read the fixture, assertion and implementation contract together. **Symbols:** `TinyAttentionModel` (L28), `__init__` (L31), `_proj` (L54), `forward` (L69), `reference_forward` (L81), `_positions` (L99), `UpdateAndAttendTest` (L103), `setUp` (L104). |
| [`extension/llm/cache/update_and_attend.py#L25`](../../../../OSS/executorch/extension/llm/cache/update_and_attend.py#L25) | The neutral ``kvcache::update_and_attend`` custom op. **Symbols:** `CacheRegistry` (L25), `__init__` (L28), `install` (L32), `uninstall` (L35), `active` (L41), `current` (L52), `update_and_attend` (L65), `_` (L111). |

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

**Coverage ledger:** 20 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
