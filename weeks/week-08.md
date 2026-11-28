# Week 08: Positions, GQA and cached decoding

Days 050–056 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Token-by-token cached decoder and cache budget.

**Prerequisite:** Pass the relevant gates from [week 07](week-07.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-050"></a>

## Day 050 — Rotary positions

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I11 — Module 11 — Positional Encoding, RoPE, and Scaling](../originals/inference-engineering-curriculum/modules/11-positional-encoding-rope-and-scaling.md). Focus on rotary positions, using the task below to select the relevant subsection.

**External entry:** [“RoFormer: Enhanced Transformer with Rotary Position Embedding”](https://arxiv.org/abs/2104.09864). See [resource verification notes](../RESOURCES.md).

**Do:** Implement RoPE with explicit position indices and compare a small hand-calculated rotation.

**Done when:** Cache offsets and reset positions are covered by tests.

**Career block:** Repeat one early coding problem without notes and compare quality. Use the [career reference](../originals/ai-career-acceleration/weeks/week-08.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-050.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-051"></a>

## Day 051 — GQA shapes

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I12 — Module 12 — MQA, GQA, and the KV Cache](../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md); [P21 — Module 21 — Attention, KV Cache, and the PyTorch Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md). Focus on gqa shapes, using the task below to select the relevant subsection.

**External entry:** [“Fast Transformer Decoding: One Write-Head is All You Need”](https://arxiv.org/abs/1911.02150). See [resource verification notes](../RESOURCES.md).

**Do:** Implement grouped-query attention with a small number of KV heads; calculate cache bytes.

**Done when:** Head mapping is correct and non-divisible head counts are rejected.

**Career block:** Act on a role using the stronger cached-decoder evidence. Use the [career reference](../originals/ai-career-acceleration/weeks/week-08.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-051.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-052"></a>

## Day 052 — KV-cache update

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I12 — Module 12 — MQA, GQA, and the KV Cache](../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md). Focus on kv-cache update, using the task below to select the relevant subsection.

**External entry:** [“Fast Transformer Decoding: One Write-Head is All You Need”](https://arxiv.org/abs/1911.02150). See [resource verification notes](../RESOURCES.md).

**Do:** Add an append-only cache and a reset path; compare full and incremental logits.

**Done when:** Test one-token, multi-token prefill and cache-capacity boundaries.

**Career block:** Draft a concise evidence summary for the profile or resume. Use the [career reference](../originals/ai-career-acceleration/weeks/week-08.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-052.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-053"></a>

## Day 053 — Sampling and stopping

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I32 — Module 32 — Decoding, Sampling, and Logits Processing](../originals/inference-engineering-curriculum/modules/32-decoding-sampling-and-logits-processing.md). Focus on sampling and stopping, using the task below to select the relevant subsection.

**External entry:** [The Curious Case of Neural Text Degeneration / nucleus sampling](https://arxiv.org/abs/1904.09751). See [resource verification notes](../RESOURCES.md).

**Do:** Implement greedy selection, temperature and top-k with clear stop-token and maximum-length rules.

**Done when:** Extreme logits remain numerically stable and stop behavior is deterministic in greedy mode.

**Career block:** Maintain the one contribution item or explicitly defer it. Use the [career reference](../originals/ai-career-acceleration/weeks/week-08.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-053.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-054"></a>

## Day 054 — Long-context costs

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I14 — Module 14 — Long Context and Memory](../originals/inference-engineering-curriculum/modules/14-long-context-and-memory.md); [I05 — Module 05 — Performance Modeling and Roofline](../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md). Focus on long-context costs, using the task below to select the relevant subsection.

**External entry:** [“Efficient Memory Management for Large Language Model Serving with PagedAttention”](https://arxiv.org/abs/2309.06180). See [resource verification notes](../RESOURCES.md).

**Do:** Estimate cache memory at three lengths and measure the feasible small cases.

**Done when:** Separate estimates from measurements and document the first resource constraint.

**Career block:** Practice a short written technical handoff for remote collaboration. Use the [career reference](../originals/ai-career-acceleration/weeks/week-08.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-054.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-055"></a>

## Day 055 — Cached-decoder gate

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P21 — Module 21 — Attention, KV Cache, and the PyTorch Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md); [I12 — Module 12 — MQA, GQA, and the KV Cache](../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md). Focus on cached-decoder gate, using the task below to select the relevant subsection.

**External entry:** [SDPA API](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html). See [resource verification notes](../RESOURCES.md).

**Do:** Run a fixed token sequence through full and cached paths and explain any mismatch from the first divergent intermediate.

**Done when:** Do not proceed to quantization while unexplained baseline parity failures remain.

**Career block:** Run a full mock segment and audit the first two months; do not wait for course completion to apply. Use the [career reference](../originals/ai-career-acceleration/weeks/week-08.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-055.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Full-sequence and incremental outputs agree within declared tolerances. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-056"></a>

## Day 056 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Full-sequence and incremental outputs agree within declared tolerances.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 11 — Positional Encoding, RoPE, and Scaling](<../originals/inference-engineering-curriculum/modules/11-positional-encoding-rope-and-scaling.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/rotary_embedding/base.py:L13-L39](../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/base.py#L13-L39) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/rotary_embedding/base.py#L13-L39).
  RoPE transforms query/key pairs using position-dependent rotations. Track the position IDs, rotary dimension, scaling policy, and cache reuse assumptions.
- **[Module 12 — MQA, GQA, and the KV Cache](<../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md#local-source-walk>)** → [vllm/vllm/v1/core/kv_cache_manager.py:L128-L154](../../OSS/vllm/vllm/v1/core/kv_cache_manager.py#L128-L154) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/kv_cache_manager.py#L128-L154).
  The KV manager maps request progress to physical cache blocks. Trace allocation, append, and free operations while distinguishing logical token positions from physical storage.
- **[Module 21 — Attention, KV Cache, and the PyTorch Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md#local-source-walk>)** → [pytorch/torch/nn/functional.py:L6507-L6533](../../OSS/pytorch/torch/nn/functional.py#L6507-L6533) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/functional.py#L6507-L6533).
  Scaled dot-product attention is a public functional boundary that can dispatch to different kernels. Follow mask, causal, dropout, and layout inputs to see why equivalent equations may take different execution paths.
- **[Module 32 — Decoding, Sampling, and Logits Processing](<../originals/inference-engineering-curriculum/modules/32-decoding-sampling-and-logits-processing.md#local-source-walk>)** → [vllm/vllm/v1/sample/ops/topk_topp_triton.py:L1614-L1640](../../OSS/vllm/vllm/v1/sample/ops/topk_topp_triton.py#L1614-L1640) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/sample/ops/topk_topp_triton.py#L1614-L1640).
  This sampler applies top-k/top-p filtering to logits on the execution path. Trace temperature, masks, random state, and returned token IDs.
- **[Module 14 — Long Context and Memory](<../originals/inference-engineering-curriculum/modules/14-long-context-and-memory.md#local-source-walk>)** → [sglang/python/sglang/srt/mem_cache/radix_cache.py:L278-L304](../../OSS/sglang/python/sglang/srt/mem_cache/radix_cache.py#L278-L304) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/mem_cache/radix_cache.py#L278-L304).
  The radix cache represents reusable token prefixes as a tree. Trace a prefix match through reference counts and KV locations to understand long-context memory reuse.
- **[Module 05 — Performance Modeling and Roofline](<../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md#local-source-walk>)** → [vllm/vllm/benchmarks/throughput.py:L1021-L1047](../../OSS/vllm/vllm/benchmarks/throughput.py#L1021-L1047) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/throughput.py#L1021-L1047).
  The benchmark harness separates workload construction, warm-up, timing, and reporting. Trace which request count and timing interval contribute to the reported throughput.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.

### [SGLang](../oss-repo-guides/sglang/README.md)
- [KV memory/cache: core](../oss-repo-guides/sglang/components/srt-mem-cache-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 59 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / Model Executor / Layers / Rotary Embedding](../oss-repo-guides/vllm/components/vllm-model-executor-layers-rotary-embedding.md) — explains the 1 source file linked from this page as part of its full component ledger of 19 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
- [Vllm / V1 / Sample](../oss-repo-guides/vllm/components/vllm-v1-sample.md) — explains the 1 source file linked from this page as part of its full component ledger of 4 tracked files.
