# Vllm / Model Executor / Layers / Pooler

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 13

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/pooler` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/pooler/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/pooler/abstract.py#L16`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/abstract.py#L16) | The interface required for all poolers used in pooling models in vLLM. **Symbols:** `Pooler` (L16), `get_supported_tasks` (L20), `get_pooling_updates` (L24), `forward` (L29). |
| [`vllm/model_executor/layers/pooler/activations.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/activations.py#L19) | Python implementation module: get_act_fn, resolve_classifier_act_fn, PoolerActivation, wraps, forward_chunk, forward. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `get_act_fn` (L19), `resolve_classifier_act_fn` (L63), `PoolerActivation` (L79), `wraps` (L81), `forward_chunk` (L90), `forward` (L93), `PoolerIdentity` (L103), `forward_chunk` (L104). |
| [`vllm/model_executor/layers/pooler/common.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/common.py#L19) | Python implementation module: PoolingParamsUpdate, __or__, apply. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `PoolingParamsUpdate` (L19), `__or__` (L23), `apply` (L28). |
| [`vllm/model_executor/layers/pooler/seqwise/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/seqwise/__init__.py#L1) | Poolers that produce an output aggregating all tokens in the sequence. |
| [`vllm/model_executor/layers/pooler/seqwise/heads.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/seqwise/heads.py#L19) | Python implementation module: SequencePoolerHead, get_supported_tasks, forward, EmbeddingPoolerHead, __init__, extra_repr. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `SequencePoolerHead` (L19), `get_supported_tasks` (L21), `forward` (L25), `EmbeddingPoolerHead` (L33), `__init__` (L34), `extra_repr` (L46), `get_supported_tasks` (L56), `forward` (L59). |
| [`vllm/model_executor/layers/pooler/seqwise/methods.py#L22`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/seqwise/methods.py#L22) | Python implementation module: SequencePoolingMethod, get_supported_tasks, get_pooling_updates, forward, CLSPool, forward. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `SequencePoolingMethod` (L22), `get_supported_tasks` (L23), `get_pooling_updates` (L26), `forward` (L30), `CLSPool` (L38), `forward` (L39), `LastPool` (L51), `forward` (L52). |
| [`vllm/model_executor/layers/pooler/seqwise/poolers.py#L44`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/seqwise/poolers.py#L44) | A layer that pools specific information from hidden states. **Symbols:** `SequencePooler` (L44), `__init__` (L53), `extra_repr` (L63), `get_supported_tasks` (L69), `get_pooling_updates` (L79), `forward` (L87), `pooler_for_embed` (L97), `pooler_for_classify` (L111). |
| [`vllm/model_executor/layers/pooler/special.py#L25`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/special.py#L25) | Dispatches calls to a sub-pooler based on the pooling task. **Symbols:** `DispatchPooler` (L25), `for_embedding` (L29), `for_seq_cls` (L38), `__init__` (L59), `get_supported_tasks` (L71), `get_pooling_updates` (L74), `replace_classifier` (L77), `forward` (L91). |
| [`vllm/model_executor/layers/pooler/tokwise/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/tokwise/__init__.py#L1) | Poolers that produce an output for each token in the sequence. |
| [`vllm/model_executor/layers/pooler/tokwise/heads.py#L21`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/tokwise/heads.py#L21) | Mean-pool complete contextual states, accumulating in FP32. **Symbols:** `_mean_pool_chunks` (L21), `TokenPoolerHead` (L38), `get_supported_tasks` (L40), `forward_chunk` (L44), `forward` (L51), `TokenEmbeddingPoolerHead` (L66), `__init__` (L67), `extra_repr` (L79). |
| [`vllm/model_executor/layers/pooler/tokwise/methods.py#L20`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/tokwise/methods.py#L20) | Python implementation module: TokenPoolingMethod, get_supported_tasks, get_pooling_updates, forward, AllPool, __init__. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `TokenPoolingMethod` (L20), `get_supported_tasks` (L21), `get_pooling_updates` (L24), `forward` (L28), `AllPool` (L36), `__init__` (L37), `extra_repr` (L50), `forward` (L56). |
| [`vllm/model_executor/layers/pooler/tokwise/poolers.py#L49`](../../../../OSS/vllm/vllm/model_executor/layers/pooler/tokwise/poolers.py#L49) | A layer that pools specific information from hidden states. **Symbols:** `TokenPooler` (L49), `__init__` (L58), `extra_repr` (L68), `get_supported_tasks` (L72), `get_pooling_updates` (L82), `forward` (L90), `pooler_for_token_embed` (L117), `pooler_for_token_classify` (L135). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 13 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
