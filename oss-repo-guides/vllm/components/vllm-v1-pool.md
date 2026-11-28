# Vllm / V1 / Pool

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/pool` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/pool/__init__.py`](../../../../OSS/vllm/vllm/v1/pool/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/pool/flash_maxsim/__init__.py#L1`](../../../../OSS/vllm/vllm/v1/pool/flash_maxsim/__init__.py#L1) | Fused Triton kernels for late-interaction (MaxSim) scoring. |
| [`vllm/v1/pool/flash_maxsim/_common.py#L9`](../../../../OSS/vllm/vllm/v1/pool/flash_maxsim/_common.py#L9) | Shared utilities for flash-maxsim kernels: padding, autotune configs, **Symbols:** `_next_pow2` (L9), `_get_configs` (L13), `_smem_budget` (L30), `_prune_configs` (L52), `_est` (L68). |
| [`vllm/v1/pool/flash_maxsim/flash_maxsim_rerank.py#L23`](../../../../OSS/vllm/vllm/v1/pool/flash_maxsim/flash_maxsim_rerank.py#L23) | Flash-MaxSim rerank: one query vs variable-length docs in a packed tensor. **Symbols:** `_round_to_bucket` (L23), `_maxsim_rerank_kernel` (L40), `_run_rerank_kernel` (L113), `flash_maxsim_rerank_direct` (L171). |
| [`vllm/v1/pool/late_interaction.py#L15`](../../../../OSS/vllm/vllm/v1/pool/late_interaction.py#L15) | Compute MaxSim for multiple query/doc pairs in mini-batches. **Symbols:** `get_late_interaction_engine_index` (L15), `build_late_interaction_query_params` (L39), `build_late_interaction_doc_params` (L50), `compute_maxsim_score_batched` (L59). |
| [`vllm/v1/pool/late_interaction_runner.py#L19`](../../../../OSS/vllm/vllm/v1/pool/late_interaction_runner.py#L19) | Worker-side state and postprocessing for late-interaction scoring. **Symbols:** `LateInteractionRunner` (L19), `__init__` (L22), `clear` (L40), `release_queries` (L45), `register_request` (L57), `on_requests_finished` (L66), `postprocess_pooler_output` (L72), `_score` (L154). |
| [`vllm/v1/pool/metadata.py#L14`](../../../../OSS/vllm/vllm/v1/pool/metadata.py#L14) | Tensors for pooling. **Symbols:** `PoolingCursor` (L14), `__getitem__` (L23), `is_partial_prefill` (L38), `is_finished` (L41), `get_finished_mask` (L44), `PoolingStates` (L48), `__init__` (L49), `clean` (L53). |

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

**Coverage ledger:** 7 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
