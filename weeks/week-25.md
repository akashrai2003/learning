# Week 25: A production runtime: vLLM as the default

Days 169–175 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Request-to-kernel source map and a real benchmark.

**Prerequisite:** Pass the relevant gates from [week 24](week-24.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-169"></a>

## Day 169 — Request path

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md). Focus on request path, using the task below to select the relevant subsection.

**External entry:** [vLLM documentation and developer guide](https://docs.vllm.ai/en/latest/). See [resource verification notes](../RESOURCES.md).

**Do:** Trace one request through the pinned vLLM checkout or your chosen primary runtime.

**Done when:** Record entry, scheduling, model execution, cache and output boundaries.

**Career block:** Recall one coding or debugging pattern relevant to runtime ownership; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-169.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-170"></a>

## Day 170 — Cache lifecycle

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md); [I31 — Module 31 — PagedAttention and KV Memory Management](../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md). Focus on cache lifecycle, using the task below to select the relevant subsection.

**External entry:** [vLLM documentation and developer guide](https://docs.vllm.ai/en/latest/). See [resource verification notes](../RESOURCES.md).

**Do:** Find cache allocation and request completion code plus one relevant test.

**Done when:** Explain where ownership and reclamation are enforced.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to runtime ownership. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-170.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-171"></a>

## Day 171 — Real workload

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md); [I34 — Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md). Focus on real workload, using the task below to select the relevant subsection.

**External entry:** [vLLM documentation and developer guide](https://docs.vllm.ai/en/latest/). See [resource verification notes](../RESOURCES.md).

**Do:** Run the existing benchmark harness with fixed arrivals and bounded concurrency.

**Done when:** Record rejected and timed-out requests rather than discarding them.

**Career block:** Add one verified runtime ownership observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-171.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-172"></a>

## Day 172 — Operating point

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md); [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md). Focus on operating point, using the task below to select the relevant subsection.

**External entry:** [Nsight Systems User Guide](https://docs.nvidia.com/nsight-systems/UserGuide/). See [resource verification notes](../RESOURCES.md).

**Do:** Sweep a small number of request rates and compare latency with throughput.

**Done when:** Select a useful operating point from stated latency/quality requirements.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-172.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-173"></a>

## Day 173 — Minimal reproduction

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md); [P60 — Module 60 — PyTorch Testing, CI, and Triage](../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md). Focus on minimal reproduction, using the task below to select the relevant subsection.

**External entry:** [vLLM documentation and developer guide](https://docs.vllm.ai/en/latest/). See [resource verification notes](../RESOURCES.md).

**Do:** Reduce one observed anomaly or confusing documented behavior to a small fixture/script.

**Done when:** Separate configuration mistakes from a reproducible runtime issue.

**Career block:** Explain runtime ownership aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-173.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-174"></a>

## Day 174 — Runtime dossier

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md). Focus on runtime dossier, using the task below to select the relevant subsection.

**External entry:** [vLLM documentation and developer guide](https://docs.vllm.ai/en/latest/). See [resource verification notes](../RESOURCES.md).

**Do:** Connect one measured behavior to a source path and document the limits of that explanation.

**Done when:** A reviewer can reproduce the result at the recorded revision.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use runtime ownership as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-174.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Relate the simulator to actual behavior without assuming identical internals. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-175"></a>

## Day 175 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Relate the simulator to actual behavior without assuming identical internals.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 46 — vLLM Internals and Contributions](<../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md#local-source-walk>)** → [vllm/vllm/v1/core/sched/scheduler.py:L728-L754](../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L728-L754) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/sched/scheduler.py#L728-L754).
  Trace one request through scheduler output, KV block allocation, worker execution, and sampled-token return; write down which process owns each state transition.
- **[Module 31 — PagedAttention and KV Memory Management](<../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md#local-source-walk>)** → [vllm/vllm/v1/core/block_pool.py:L103-L129](../../OSS/vllm/vllm/v1/core/block_pool.py#L103-L129) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/block_pool.py#L103-L129).
  The block pool owns physical KV blocks and reference counts. Follow allocation and eviction to connect PagedAttention’s logical block table to memory management.
- **[Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](<../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md#local-source-walk>)** → [sglang/python/sglang/srt/managers/scheduler.py:L2240-L2266](../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L2240-L2266) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L2240-L2266).
  The scheduler event loop ingests requests, chooses a batch, and coordinates model-worker progress. Compare prefill/decode choices with the queue and radix-cache state before attributing throughput gains.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 60 — PyTorch Testing, CI, and Triage](<../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md#local-source-walk>)** → [pytorch/test/test_torch.py:L5184-L5210](../../OSS/pytorch/test/test_torch.py#L5184-L5210) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L5184-L5210).
  This test makes device semantics executable: inspect its fixture, assertion, and failure case, then trace the implementation that satisfies the expected behavior.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [Strata](../oss-repo-guides/Strata/README.md)
- [Terminal server request and runtime support](../oss-repo-guides/Strata/components/terminal-server-request-and-runtime-support.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [Basalt](../oss-repo-guides/basalt/README.md)
- [Include / Basalt / Model](../oss-repo-guides/basalt/components/include-basalt-model.md) — explains the 1 source file linked from this page as part of its full component ledger of 11 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 037: test / direct files, ao, autograd, backends, more](../oss-repo-guides/pytorch/components/037-test-direct-files-ao-autograd-backends-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 192 tracked files.

### [SGLang](../oss-repo-guides/sglang/README.md)
- [SRT managers](../oss-repo-guides/sglang/components/srt-managers.md) — explains the 1 source file linked from this page as part of its full component ledger of 70 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 2 source files linked from this page as part of its full component ledger of 20 tracked files.
