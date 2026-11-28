# Week 21: Online softmax and efficient attention

Days 141–147 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Tiled attention prototype and attention IO note.

**Prerequisite:** Pass the relevant gates from [week 20](week-20.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-141"></a>

## Day 141 — Online recurrence

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I29 — Module 29 — Attention IO Complexity and Online Softmax](../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md). Focus on online recurrence, using the task below to select the relevant subsection.

**External entry:** [Online normalizer calculation for softmax](https://arxiv.org/abs/1805.02867). See [resource verification notes](../RESOURCES.md).

**Do:** Derive the running maximum, denominator and weighted-value update for softmax.

**Done when:** A hand-worked split vector matches ordinary stable softmax.

**Career block:** Recall one coding or debugging pattern relevant to attention IO; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-141.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-142"></a>

## Day 142 — Chunked implementation

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I29 — Module 29 — Attention IO Complexity and Online Softmax](../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md). Focus on chunked implementation, using the task below to select the relevant subsection.

**External entry:** [Online normalizer calculation for softmax](https://arxiv.org/abs/1805.02867). See [resource verification notes](../RESOURCES.md).

**Do:** Implement the recurrence in a readable CPU/PyTorch attention prototype.

**Done when:** Different chunk sizes give matching outputs within tolerance.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to attention IO. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-142.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-143"></a>

## Day 143 — FlashAttention mechanism

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I30 — Module 30 — FlashAttention Evolution](../originals/inference-engineering-curriculum/modules/30-flashattention-evolution.md). Focus on flashattention mechanism, using the task below to select the relevant subsection.

**External entry:** [FlashAttention](https://arxiv.org/abs/2205.14135). See [resource verification notes](../RESOURCES.md).

**Do:** Read the original algorithm and map its IO argument to your prototype.

**Done when:** Separate algorithmic memory savings from GPU implementation claims.

**Career block:** Add one verified attention IO observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-143.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-144"></a>

## Day 144 — Mask and tail cases

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I10 — Module 10 — MHA, Masking, and Causal Attention](../originals/inference-engineering-curriculum/modules/10-mha-masking-and-causal-attention.md); [I29 — Module 29 — Attention IO Complexity and Online Softmax](../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md). Focus on mask and tail cases, using the task below to select the relevant subsection.

**External entry:** [“Attention Is All You Need”](https://papers.neurips.cc/paper/7181-attention-is-all-you-need.pdf). See [resource verification notes](../RESOURCES.md).

**Do:** Add causal masking, uneven lengths and documented behavior for fully masked rows.

**Done when:** Compare with the existing explicit attention oracle.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-144.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-145"></a>

## Day 145 — Attention benchmark

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I30 — Module 30 — FlashAttention Evolution](../originals/inference-engineering-curriculum/modules/30-flashattention-evolution.md); [P21 — Module 21 — Attention, KV Cache, and the PyTorch Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md). Focus on attention benchmark, using the task below to select the relevant subsection.

**External entry:** [FlashAttention](https://arxiv.org/abs/2205.14135). See [resource verification notes](../RESOURCES.md).

**Do:** Compare oracle, prototype and available SDPA paths at feasible shapes.

**Done when:** Record peak memory, numerical error and the actual selected backend if observable.

**Career block:** Explain attention IO aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-145.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-146"></a>

## Day 146 — Attention gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [I29 — Module 29 — Attention IO Complexity and Online Softmax](../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md); [I30 — Module 30 — FlashAttention Evolution](../originals/inference-engineering-curriculum/modules/30-flashattention-evolution.md). Focus on attention gate, using the task below to select the relevant subsection.

**External entry:** [Online normalizer calculation for softmax](https://arxiv.org/abs/1805.02867). See [resource verification notes](../RESOURCES.md).

**Do:** Explain the recurrence without notes and summarize when each path is useful.

**Done when:** No claim of matching a production FlashAttention kernel from a Python prototype.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use attention IO as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-146.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain exact tiled attention without requiring a giant score matrix. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-147"></a>

## Day 147 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain exact tiled attention without requiring a giant score matrix.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 29 — Attention IO Complexity and Online Softmax](<../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md#local-source-walk>)** → [vllm/vllm/v1/attention/backends/flash_attn.py:L392-L418](../../OSS/vllm/vllm/v1/attention/backends/flash_attn.py#L392-L418) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/attention/backends/flash_attn.py#L392-L418).
  The attention backend receives query, key, value, and block/sequence metadata. Use its layout and launch contract to connect IO complexity to what the kernel can reuse.
- **[Module 30 — FlashAttention Evolution](<../originals/inference-engineering-curriculum/modules/30-flashattention-evolution.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml-cuda/fattn.cu:L550-L576](../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cu#L550-L576) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn.cu#L550-L576).
  This CUDA implementation exposes the fused attention kernel route. Trace tile selection, mask handling, and the relationship between the graph op and kernel launch.
- **[Module 10 — MHA, Masking, and Causal Attention](<../originals/inference-engineering-curriculum/modules/10-mha-masking-and-causal-attention.md#local-source-walk>)** → [vllm/vllm/v1/attention/backends/flash_attn.py:L392-L418](../../OSS/vllm/vllm/v1/attention/backends/flash_attn.py#L392-L418) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/attention/backends/flash_attn.py#L392-L418).
  The backend wrapper selects an attention implementation and metadata contract; pair it with the CUDA kernel source below to separate dispatch from math.
- **[Module 21 — Attention, KV Cache, and the PyTorch Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md#local-source-walk>)** → [pytorch/torch/nn/functional.py:L6507-L6533](../../OSS/pytorch/torch/nn/functional.py#L6507-L6533) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/functional.py#L6507-L6533).
  Scaled dot-product attention is a public functional boundary that can dispatch to different kernels. Follow mask, causal, dropout, and layout inputs to see why equivalent equations may take different execution paths.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML CUDA Attention And Position](../oss-repo-guides/llama.cpp/components/ggml-cuda-attention-and-position.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / V1 / Attention](../oss-repo-guides/vllm/components/vllm-v1-attention.md) — explains the 1 source file linked from this page as part of its full component ledger of 133 tracked files.
