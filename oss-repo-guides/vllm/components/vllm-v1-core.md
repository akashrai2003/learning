# Vllm / V1 / Core

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 20

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/core` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

### The scheduler owns logical work; the cache manager owns physical blocks

The control loop begins in [`EngineCore.step`](../../../../OSS/vllm/vllm/v1/engine/core.py#L710-L771). `EngineCore` collects admitted requests and calls the scheduler. The scheduler owns request state (`waiting`, `running`, preempted/finished), chooses a per-step token budget, and emits a `SchedulerOutput`; it does not execute transformer math. The GPU worker consumes that output and returns sampled-token/finish data. The engine then calls `Scheduler.update_from_output` so logical request state catches up with what the worker completed.

The key hand-off is [`Scheduler.schedule`](../../../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L732-L820). Read it as a sequence of decisions: consider running requests and their decode work, admit waiting prefills under token/sequence limits, request KV capacity, preempt/requeue when the chosen work does not fit, and serialize enough metadata for the worker to build block tables. The inverse path in [`update_from_output`](../../../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L2392-L2445) consumes worker results and releases request state only when the finish contract says it is safe.

KV allocation has multiple owners, not one cache class. [`KVCacheManager`](../../../../OSS/vllm/vllm/v1/core/kv_cache_manager.py#L132-L178) is the request-facing facade; it delegates by cache group/type to coordinators and single-type managers. [`BlockPool`](../../../../OSS/vllm/vllm/v1/core/block_pool.py#L107-L180) owns reusable physical block objects and prefix-cache lookup. [`kv_cache_planning.py`](../../../../OSS/vllm/vllm/v1/core/kv_cache_planning.py#L64-L130) determines layer grouping and memory fit before a request arrives. `kv_cache_utils.py` defines cache identity and block hashing. Keep these separate while reading: planning chooses a layout; allocation assigns blocks; hashing decides whether an existing prefix can be reused.

The output structure under `sched/output.py` is the bridge to execution. It carries new request prompt data and cached-request deltas, token counts/positions, block IDs and scheduling metadata. The worker converts those values into device tensors and block tables. A change to a scheduler field therefore needs a matching reader in the runner and a serialization/process-boundary check if multiprocess execution uses it.

#### Cache correctness invariants

- A block is reusable only when its identity covers every input that can alter the stored hidden/KV state. Read `get_request_block_hasher` and salt/config inputs beside the prefix-cache tests; do not assume token IDs alone always define the key.
- Allocation and free events must preserve reference/pin ownership across prefix hits, preemption, asynchronous KV import/offload, and deferred GPU work. Freeing a physical block before its last consumer is done is a data race, not just a cache miss.
- Hybrid models can have different page sizes and state shapes by layer. `KVCacheCoordinator` and the per-type manager decide group-specific allocation; a flat `num_tokens / block_size` mental model can be wrong.
- Encoder output caching is distinct from decoder KV caching. `EncoderCacheManager` tracks multimodal encoder work and cache events; it does not replace `KVCacheManager`.

#### Trace one request by hand

1. Read the [`SchedulerOutput`/request DTO definitions](../../../../OSS/vllm/vllm/v1/core/sched/output.py#L43-L160), then draw one new prefill and one cached decode request.
2. At [`schedule`](../../../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L732-L820), record request status, scheduled tokens, already-computed prompt tokens, cache groups, allocated block IDs, and any preemption.
3. Follow those fields into [`BlockTables`](../../../../OSS/vllm/vllm/v1/worker/gpu/block_table.py#L34-L90) and the model runner's attention metadata. Check whether the worker sees logical request order or physical block order.
4. Return the sampled output to [`update_from_output`](../../../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L2392-L2445). Mark when each block is reusable, when the request is finished, and what happens if the request is aborted during an async KV transfer.

Pair this trace with [`test_scheduler.py`](../../../../OSS/vllm/tests/v1/core/test_scheduler.py#L125-L180), [`test_kv_cache_planning.py`](../../../../OSS/vllm/tests/v1/core/test_kv_cache_planning.py#L1-L80), and prefix-cache cases in [`test_prefix_caching.py`](../../../../OSS/vllm/tests/v1/core/test_prefix_caching.py#L1-L80). A test file may cover several connected owners; follow its fixture and assertion rather than treating a passing scheduler test as proof of a device kernel.

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/core/__init__.py`](../../../../OSS/vllm/vllm/v1/core/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/core/block_pool.py#L38`](../../../../OSS/vllm/vllm/v1/core/block_pool.py#L38) | Cache of blocks that are used for prefix caching, from block hash to **Symbols:** `BlockHashToBlockMap` (L38), `__init__` (L56), `get_one_block` (L66), `contain` (L71), `insert` (L78), `pop` (L84), `__len__` (L99), `clear` (L102). |
| [`vllm/v1/core/encoder_cache_manager.py#L25`](../../../../OSS/vllm/vllm/v1/core/encoder_cache_manager.py#L25) | Manages caching of encoder outputs for multimodal models in vLLM V1. **Symbols:** `EncoderCacheManager` (L25), `create_manager` (L81), `__init__` (L93), `_record_event` (L114), `try_rollback_allocations` (L118), `take_events` (L148), `reset` (L159), `check_and_update_cache` (L176). |
| [`vllm/v1/core/kv_cache_config_builder.py#L19`](../../../../OSS/vllm/vllm/v1/core/kv_cache_config_builder.py#L19) | Interface and resolution for pluggable KV cache config builders. **Symbols:** `KVCacheConfigBuilder` (L19), `get_kv_cache_groups` (L37), `get_kv_cache_config_from_groups` (L55), `_get_pool_bytes_per_block` (L71), `get_kv_cache_config_builder` (L86). |
| [`vllm/v1/core/kv_cache_coordinator.py#L29`](../../../../OSS/vllm/vllm/v1/core/kv_cache_coordinator.py#L29) | Prompt positions that sparse retention keeps reachable. **Symbols:** `_validate_prefix_cache_retention_interval` (L29), `replay_boundaries` (L61), `KVCacheCoordinator` (L83), `__init__` (L88), `get_num_blocks_to_allocate` (L146), `allocate_new_computed_blocks` (L224), `allocate_new_blocks` (L277), `get_num_cacheable_tokens` (L312). |
| [`vllm/v1/core/kv_cache_manager.py#L36`](../../../../OSS/vllm/vllm/v1/core/kv_cache_manager.py#L36) | The allocation result of KVCacheManager, work as the interface between **Symbols:** `KVCacheBlocks` (L36), `__add__` (L57), `get_block_ids` (L67), `get_block_ids` (L75), `get_block_ids` (L82), `get_unhashed_block_ids` (L110), `get_unhashed_block_ids_all_groups` (L115), `new_empty` (L127). |
| [`vllm/v1/core/kv_cache_metrics.py#L16`](../../../../OSS/vllm/vllm/v1/core/kv_cache_metrics.py#L16) | KV cache metrics tracking. **Symbols:** `BlockMetricsState` (L16), `__init__` (L19), `record_access` (L26), `get_lifetime_seconds` (L31), `get_idle_time_seconds` (L35), `get_reuse_gaps_seconds` (L39), `KVCacheMetricsCollector` (L46), `__init__` (L49). |
| [`vllm/v1/core/kv_cache_planning.py#L64`](../../../../OSS/vllm/vllm/v1/core/kv_cache_planning.py#L64) | KV cache planning: grouping, sizing, and memory-fit logic. **Symbols:** `_more_kv_cache_memory_hint` (L64), `_check_enough_kv_cache_memory` (L99), `can_share_block_table` (L141), `_bucket_layers` (L153), `_pool_bytes_per_block` (L168), `_pool_bytes_per_block_from_builder` (L178), `unify_kv_cache_spec_page_size` (L214), `_get_kv_cache_groups_uniform_page_size` (L280). |
| [`vllm/v1/core/kv_cache_utils.py#L58`](../../../../OSS/vllm/vllm/v1/core/kv_cache_utils.py#L58) | KV-Cache Utilities. **Symbols:** `make_block_hash_with_group_id` (L58), `get_block_hash` (L70), `get_group_id` (L75), `maybe_convert_block_hash` (L80), `resolve_none_hash_seed` (L115), `get_none_hash_seed` (L131), `init_none_hash` (L144), `KVCacheBlock` (L160). |
| [`vllm/v1/core/sched/__init__.py`](../../../../OSS/vllm/vllm/v1/core/sched/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/core/sched/async_scheduler.py#L10`](../../../../OSS/vllm/vllm/v1/core/sched/async_scheduler.py#L10) | Python implementation module: AsyncScheduler, __init__, _update_after_schedule. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `AsyncScheduler` (L10), `__init__` (L11), `_update_after_schedule` (L18). |
| [`vllm/v1/core/sched/diffusion_scheduler.py#L12`](../../../../OSS/vllm/vllm/v1/core/sched/diffusion_scheduler.py#L12) | Canvas-width handling and async read deferral for diffusion requests. **Symbols:** `diffusion_canvas_width` (L12), `_read_in_flight` (L20), `DiffusionScheduler` (L37), `update_draft_token_ids` (L38), `DiffusionAsyncScheduler` (L52), `schedule` (L53). |
| [`vllm/v1/core/sched/interface.py#L24`](../../../../OSS/vllm/vllm/v1/core/sched/interface.py#L24) | Scheduler pause state. **Symbols:** `PauseState` (L24), `SchedulerInterface` (L38), `__init__` (L40), `schedule` (L54), `get_grammar_bitmask` (L87), `update_from_output` (L93), `update_draft_token_ids` (L114), `update_draft_token_ids_in_output` (L125). |
| [`vllm/v1/core/sched/output.py#L43`](../../../../OSS/vllm/vllm/v1/core/sched/output.py#L43) | Scheduled prefill/decode request and input counts. **Symbols:** `NewRequestData` (L43), `from_request` (L60), `__setstate__` (L86), `prompt_len` (L92), `__repr__` (L99), `anon_repr` (L118), `CachedRequestData` (L141), `anon_repr` (L152). |
| [`vllm/v1/core/sched/pp_utils.py#L14`](../../../../OSS/vllm/vllm/v1/core/sched/pp_utils.py#L14) | Caps each PP step's token budget at the uncached prefill backlog / **Symbols:** `PPMicrobatchCap` (L14), `__init__` (L19), `create` (L27), `apply` (L41), `_num_cached_tokens` (L75). |
| [`vllm/v1/core/sched/prefix_lm_scheduler.py#L31`](../../../../OSS/vllm/vllm/v1/core/sched/prefix_lm_scheduler.py#L31) | Prefix caching for PrefixLM requests, which send their prefix length in **Symbols:** `prefix_lm_len` (L31), `prefix_lm_salt` (L46), `_request_prefix_lm_len` (L55), `PrefixLMScheduler` (L59), `__new__` (L60), `add_request` (L68), `_salt_by_kind` (L88), `_get_local_prefix_cache_hit` (L106). |
| [`vllm/v1/core/sched/request_queue.py#L14`](../../../../OSS/vllm/vllm/v1/core/sched/request_queue.py#L14) | Enum for scheduling policies. **Symbols:** `SchedulingPolicy` (L14), `RequestQueue` (L21), `add_request` (L25), `pop_request` (L30), `peek_request` (L35), `prepend_request` (L40), `prepend_requests` (L45), `remove_request` (L51). |
| [`vllm/v1/core/sched/scheduler.py#L103`](../../../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L103) | Python implementation module: Scheduler, __init__, _drafts_unused, _min_in_flight_output_tokens, _mamba_block_aligned_split, _get_local_prefix_cache_hit. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `Scheduler` (L103), `__init__` (L106), `_drafts_unused` (L533), `_min_in_flight_output_tokens` (L576), `_mamba_block_aligned_split` (L583), `_get_local_prefix_cache_hit` (L697), `_reserve_prefill_lookahead` (L711), `schedule` (L732). |
| [`vllm/v1/core/sched/utils.py#L10`](../../../../OSS/vllm/vllm/v1/core/sched/utils.py#L10) | Check if the tail of token_ids contains a repeating pattern. **Symbols:** `_has_repeating_pattern` (L10), `check_sequence_repetition` (L28), `remove_all` (L65), `check_stop` (L98). |
| [`vllm/v1/core/single_type_kv_cache_manager.py#L48`](../../../../OSS/vllm/vllm/v1/core/single_type_kv_cache_manager.py#L48) | An abstract base class for a manager that handle the kv cache management **Symbols:** `SingleTypeKVCacheManager` (L48), `Params` (L54), `config` (L74), `layer_config` (L79), `prefix_cacheable` (L84), `prefix_replay_tokens` (L89), `sliding_window_reach` (L94), `can_share_block_table` (L99). |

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

**Coverage ledger:** 20 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 12 — MQA, GQA, and the KV Cache](../../../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md)
- [Module 31 — PagedAttention and KV Memory Management](../../../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md)
- [Module 46 — vLLM Internals and Contributions](../../../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md)
- [Capstone 04 — Mini Paged and Continuously Batched Serving Engine](../../../originals/inference-engineering-curriculum/projects/04-mini-serving-engine.md)

### Combined weekly plans
- [Week 08: Positions, GQA and cached decoding](../../../weeks/week-08.md)
- [Week 10: Quality evaluation and a stronger serving report](../../../weeks/week-10.md)
- [Week 12: Buffer 1 — repair fundamentals and assess the first quarter](../../../weeks/week-12.md)
- [Week 14: TorchAO, advanced quantization and low-bit limits](../../../weeks/week-14.md)
- [Week 23: Cache allocation and serving schedules](../../../weeks/week-23.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 25: A production runtime: vLLM as the default](../../../weeks/week-25.md)
- [Week 35: One upstream-quality contribution](../../../weeks/week-35.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
