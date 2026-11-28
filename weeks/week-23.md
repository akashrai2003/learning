# Week 23: Cache allocation and serving schedules

Days 155–161 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Deterministic paged-cache and batching simulator.

**Prerequisite:** Pass the relevant gates from [week 22](week-22.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-155"></a>

## Day 155 — Paged-cache model

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I31 — Module 31 — PagedAttention and KV Memory Management](../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md). Focus on paged-cache model, using the task below to select the relevant subsection.

**External entry:** [Efficient Memory Management with PagedAttention](https://arxiv.org/abs/2309.06180). See [resource verification notes](../RESOURCES.md).

**Do:** Implement a small block allocator simulation with request ownership and reference counts.

**Done when:** Allocate/free/reset sequences preserve invariants and reclaim all blocks.

**Career block:** Recall one coding or debugging pattern relevant to serving fairness; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-155.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-156"></a>

## Day 156 — Continuous batching

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I34 — Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md). Focus on continuous batching, using the task below to select the relevant subsection.

**External entry:** [vLLM optimization and chunked-prefill guide](https://docs.vllm.ai/en/latest/configuration/optimization/). See [resource verification notes](../RESOURCES.md).

**Do:** Add a discrete-time scheduler over fixed synthetic arrivals and token costs.

**Done when:** Requests finish exactly once and completed cache blocks are released.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to serving fairness. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-156.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-157"></a>

## Day 157 — Prefill and fairness

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I34 — Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md). Focus on prefill and fairness, using the task below to select the relevant subsection.

**External entry:** [vLLM optimization and chunked-prefill guide](https://docs.vllm.ai/en/latest/configuration/optimization/). See [resource verification notes](../RESOURCES.md).

**Do:** Add a bounded prefill budget and compare waiting-time behavior.

**Done when:** Test a long prompt mixed with short requests and record starvation risk.

**Career block:** Add one verified serving fairness observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-157.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-158"></a>

## Day 158 — Prefix reuse

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I31 — Module 31 — PagedAttention and KV Memory Management](../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md); [I34 — Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md). Focus on prefix reuse, using the task below to select the relevant subsection.

**External entry:** [Efficient Memory Management with PagedAttention](https://arxiv.org/abs/2309.06180). See [resource verification notes](../RESOURCES.md).

**Do:** Simulate shared-prefix blocks with explicit ownership and eviction rules.

**Done when:** Eviction cannot free blocks still referenced by another request.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-158.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-159"></a>

## Day 159 — Speculation survey

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I33 — Module 33 — Speculative Decoding](../originals/inference-engineering-curriculum/modules/33-speculative-decoding.md). Focus on speculation survey, using the task below to select the relevant subsection.

**External entry:** [Accelerating Large Language Model Decoding with Speculative Sampling](https://proceedings.mlr.press/v202/leviathan23a.html). See [resource verification notes](../RESOURCES.md).

**Do:** Work through a tiny acceptance example and model proposal/verification cost.

**Done when:** Distinguish a cost simulation from distribution-correct speculative sampling.

**Career block:** Explain serving fairness aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-159.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-160"></a>

## Day 160 — Scheduler report

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [I32 — Module 32 — Decoding, Sampling, and Logits Processing](../originals/inference-engineering-curriculum/modules/32-decoding-sampling-and-logits-processing.md); [I34 — Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md). Focus on scheduler report, using the task below to select the relevant subsection.

**External entry:** [The Curious Case of Neural Text Degeneration / nucleus sampling](https://arxiv.org/abs/1904.09751). See [resource verification notes](../RESOURCES.md).

**Do:** Report TTFT, completion latency, fragmentation and failures on one fixed arrival trace.

**Done when:** Label all results simulated and make no real-runtime throughput claim.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use serving fairness as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-160.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain fairness, cache reclamation and request-level metrics. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-161"></a>

## Day 161 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain fairness, cache reclamation and request-level metrics.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 31 — PagedAttention and KV Memory Management](<../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md#local-source-walk>)** → [vllm/vllm/v1/core/block_pool.py:L103-L129](../../OSS/vllm/vllm/v1/core/block_pool.py#L103-L129) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/block_pool.py#L103-L129).
  The block pool owns physical KV blocks and reference counts. Follow allocation and eviction to connect PagedAttention’s logical block table to memory management.
- **[Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](<../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md#local-source-walk>)** → [sglang/python/sglang/srt/managers/scheduler.py:L2240-L2266](../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L2240-L2266) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L2240-L2266).
  The scheduler event loop ingests requests, chooses a batch, and coordinates model-worker progress. Compare prefill/decode choices with the queue and radix-cache state before attributing throughput gains.
- **[Module 33 — Speculative Decoding](<../originals/inference-engineering-curriculum/modules/33-speculative-decoding.md#local-source-walk>)** → [sglang/python/sglang/srt/speculative/base_spec_worker.py:L43-L69](../../OSS/sglang/python/sglang/srt/speculative/base_spec_worker.py#L43-L69) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/speculative/base_spec_worker.py#L43-L69).
  The speculative worker separates draft generation from target verification and accepted-token commit. Follow the state that is rolled back or retained after rejection.
- **[Module 32 — Decoding, Sampling, and Logits Processing](<../originals/inference-engineering-curriculum/modules/32-decoding-sampling-and-logits-processing.md#local-source-walk>)** → [vllm/vllm/v1/sample/ops/topk_topp_triton.py:L1614-L1640](../../OSS/vllm/vllm/v1/sample/ops/topk_topp_triton.py#L1614-L1640) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/sample/ops/topk_topp_triton.py#L1614-L1640).
  This sampler applies top-k/top-p filtering to logits on the execution path. Trace temperature, masks, random state, and returned token IDs.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [Strata](../oss-repo-guides/Strata/README.md)
- [Terminal server request and runtime support](../oss-repo-guides/Strata/components/terminal-server-request-and-runtime-support.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [Basalt](../oss-repo-guides/basalt/README.md)
- [Include / Basalt / Model](../oss-repo-guides/basalt/components/include-basalt-model.md) — explains the 1 source file linked from this page as part of its full component ledger of 11 tracked files.

### [SGLang](../oss-repo-guides/sglang/README.md)
- [SRT managers](../oss-repo-guides/sglang/components/srt-managers.md) — explains the 1 source file linked from this page as part of its full component ledger of 70 tracked files.
- [SRT speculative](../oss-repo-guides/sglang/components/srt-speculative.md) — explains the 1 source file linked from this page as part of its full component ledger of 77 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
- [Vllm / V1 / Sample](../oss-repo-guides/vllm/components/vllm-v1-sample.md) — explains the 1 source file linked from this page as part of its full component ledger of 4 tracked files.
