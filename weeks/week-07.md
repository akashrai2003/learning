# Week 07: One reference Transformer

Days 043–049 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Tested decoder block with explicit shape contracts.

**Prerequisite:** Pass the relevant gates from [week 06](week-06.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-043"></a>

## Day 043 — Decoder contract

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I06 — Module 06 — The Transformer Forward Pass](../originals/inference-engineering-curriculum/modules/06-transformer-forward-pass.md); [I07 — Module 07 — Tokenization, Embeddings, and Logits](../originals/inference-engineering-curriculum/modules/07-tokenization-embeddings-and-logits.md); [P20 — Module 20 — Transformer in PyTorch](../originals/pytorch-systems-and-deployment-curriculum/modules/20-transformer-in-pytorch.md). Focus on decoder contract, using the task below to select the relevant subsection.

**External entry:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762). See [resource verification notes](../RESOURCES.md).

**Do:** Choose a tiny dense decoder configuration; write shape and parameter-count tables and implement embeddings plus output projection.

**Done when:** Check token bounds, vocabulary dimension and weight-tying assumptions.

**Career block:** Implement a basic rate limiter or bounded cache exercise. Use the [career reference](../originals/ai-career-acceleration/weeks/week-07.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-043.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-044"></a>

## Day 044 — Normalization and FFN

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I08 — Module 08 — Normalization, Residuals, and Stability](../originals/inference-engineering-curriculum/modules/08-normalization-residuals-and-stability.md); [I09 — Module 09 — FFNs, Activations, and SwiGLU](../originals/inference-engineering-curriculum/modules/09-ffn-activations-and-swiglu.md). Focus on normalization and ffn, using the task below to select the relevant subsection.

**External entry:** [Layer Normalization](https://arxiv.org/abs/1607.06450). See [resource verification notes](../RESOURCES.md).

**Do:** Implement RMSNorm and a SwiGLU-style FFN in readable PyTorch, keeping float64 checks for small inputs.

**Done when:** Verify epsilon placement, dimensions and extreme input behavior.

**Career block:** Take one high-fit application or interview next step. Use the [career reference](../originals/ai-career-acceleration/weeks/week-07.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-044.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-045"></a>

## Day 045 — Causal attention oracle

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I10 — Module 10 — MHA, Masking, and Causal Attention](../originals/inference-engineering-curriculum/modules/10-mha-masking-and-causal-attention.md). Focus on causal attention oracle, using the task below to select the relevant subsection.

**External entry:** [“Attention Is All You Need”](https://papers.neurips.cc/paper/7181-attention-is-all-you-need.pdf). See [resource verification notes](../RESOURCES.md).

**Do:** Write explicit QK transpose, mask, softmax and value aggregation before using an optimized API.

**Done when:** Changing future tokens cannot change earlier-token outputs.

**Career block:** Draft an explanation of cache bytes using the actual decoder plan. Use the [career reference](../originals/ai-career-acceleration/weeks/week-07.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-045.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-046"></a>

## Day 046 — Assemble the block

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P20 — Module 20 — Transformer in PyTorch](../originals/pytorch-systems-and-deployment-curriculum/modules/20-transformer-in-pytorch.md); [I06 — Module 06 — The Transformer Forward Pass](../originals/inference-engineering-curriculum/modules/06-transformer-forward-pass.md). Focus on assemble the block, using the task below to select the relevant subsection.

**External entry:** [Scaled dot-product attention](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html). See [resource verification notes](../RESOURCES.md).

**Do:** Combine residuals, attention and FFN into a tiny decoder with named intermediates.

**Done when:** Each intermediate shape and dtype matches the written contract.

**Career block:** Trace one relevant runtime symbol for an interview story. Use the [career reference](../originals/ai-career-acceleration/weeks/week-07.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-046.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-047"></a>

## Day 047 — Reference comparison

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P20 — Module 20 — Transformer in PyTorch](../originals/pytorch-systems-and-deployment-curriculum/modules/20-transformer-in-pytorch.md); [P21 — Module 21 — Attention, KV Cache, and the PyTorch Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md). Focus on reference comparison, using the task below to select the relevant subsection.

**External entry:** [Scaled dot-product attention](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html). See [resource verification notes](../RESOURCES.md).

**Do:** Compare the attention oracle against PyTorch SDPA with the same mask and scale.

**Done when:** Cover batch one, odd sequence lengths and at least two head dimensions.

**Career block:** Rehearse a memory-pressure incident and distinguish evidence from guesses. Use the [career reference](../originals/ai-career-acceleration/weeks/week-07.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-047.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-048"></a>

## Day 048 — Decoder reconstruction

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [I06 — Module 06 — The Transformer Forward Pass](../originals/inference-engineering-curriculum/modules/06-transformer-forward-pass.md); [P20 — Module 20 — Transformer in PyTorch](../originals/pytorch-systems-and-deployment-curriculum/modules/20-transformer-in-pytorch.md). Focus on decoder reconstruction, using the task below to select the relevant subsection.

**External entry:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762). See [resource verification notes](../RESOURCES.md).

**Do:** Rebuild attention from an empty file and run the decoder parity suite.

**Done when:** Explain the dominant parameters and memory allocations.

**Career block:** Review coding gaps, improve the existing portfolio page and act on one current opportunity. Use the [career reference](../originals/ai-career-acceleration/weeks/week-07.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-048.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Causal attention and feed-forward outputs agree with independent references. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-049"></a>

## Day 049 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Causal attention and feed-forward outputs agree with independent references.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 06 — The Transformer Forward Pass](<../originals/inference-engineering-curriculum/modules/06-transformer-forward-pass.md#local-source-walk>)** → [vllm/vllm/model_executor/models/llama.py:L343-L369](../../OSS/vllm/vllm/model_executor/models/llama.py#L343-L369) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/models/llama.py#L343-L369).
  Follow the model’s `forward` path from token IDs through embeddings, transformer layers, and logits; annotate every major tensor shape.
- **[Module 07 — Tokenization, Embeddings, and Logits](<../originals/inference-engineering-curriculum/modules/07-tokenization-embeddings-and-logits.md#local-source-walk>)** → [llama.cpp/src/llama-vocab.cpp:L4647-L4673](../../OSS/llama.cpp/src/llama-vocab.cpp#L4647-L4673) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-vocab.cpp#L4647-L4673).
  Tokenization is an explicit model artifact contract. Trace normalization, token lookup, special-token handling, and the reverse detokenization path.
- **[Module 20 — Transformer in PyTorch](<../originals/pytorch-systems-and-deployment-curriculum/modules/20-transformer-in-pytorch.md#local-source-walk>)** → [pytorch/torch/nn/modules/transformer.py:L659-L685](../../OSS/pytorch/torch/nn/modules/transformer.py#L659-L685) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/transformer.py#L659-L685).
  This layer makes the transformer block’s normalization, attention, feed-forward, and residual wiring explicit; compare its tensor shapes with the module’s hand-written forward pass.
- **[Module 08 — Normalization, Residuals, and Stability](<../originals/inference-engineering-curriculum/modules/08-normalization-residuals-and-stability.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/layernorm.py:L35-L61](../../OSS/vllm/vllm/model_executor/layers/layernorm.py#L35-L61) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/layernorm.py#L35-L61).
  RMSNorm shows the normalization input/output contract and where scale parameters enter. Compare accumulation dtype and residual placement with the module’s stability discussion.
- **[Module 09 — FFNs, Activations, and SwiGLU](<../originals/inference-engineering-curriculum/modules/09-ffn-activations-and-swiglu.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/fused_moe/layer.py:L91-L117](../../OSS/vllm/vllm/model_executor/layers/fused_moe/layer.py#L91-L117) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/fused_moe/layer.py#L91-L117).
  The MoE layer connects router scores, top-k expert choice, token permutation, expert compute, and output reduction. Follow the tensor shape at each boundary.
- **[Module 10 — MHA, Masking, and Causal Attention](<../originals/inference-engineering-curriculum/modules/10-mha-masking-and-causal-attention.md#local-source-walk>)** → [vllm/vllm/v1/attention/backends/flash_attn.py:L392-L418](../../OSS/vllm/vllm/v1/attention/backends/flash_attn.py#L392-L418) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/attention/backends/flash_attn.py#L392-L418).
  The backend wrapper selects an attention implementation and metadata contract; pair it with the CUDA kernel source below to separate dispatch from math.
- **[Module 21 — Attention, KV Cache, and the PyTorch Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md#local-source-walk>)** → [pytorch/torch/nn/functional.py:L6507-L6533](../../OSS/pytorch/torch/nn/functional.py#L6507-L6533) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/functional.py#L6507-L6533).
  Scaled dot-product attention is a public functional boundary that can dispatch to different kernels. Follow mask, causal, dropout, and layout inputs to see why equivalent equations may take different execution paths.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Src Model Loading GGUF And Vocabulary](../oss-repo-guides/llama.cpp/components/src-model-loading-gguf-and-vocabulary.md) — explains the 1 source file linked from this page as part of its full component ledger of 6 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 281 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Model Executor / Layers](../oss-repo-guides/vllm/components/vllm-model-executor-layers-direct-files.md) — explains the 1 source file linked from this page as part of its full component ledger of 21 tracked files.
- [Vllm / Model Executor / Layers / Fused Moe](../oss-repo-guides/vllm/components/vllm-model-executor-layers-fused-moe-direct-files.md) — explains the 1 source file linked from this page as part of its full component ledger of 31 tracked files.
- [Vllm / V1 / Attention](../oss-repo-guides/vllm/components/vllm-v1-attention.md) — explains the 1 source file linked from this page as part of its full component ledger of 133 tracked files.
- [vLLM model family: Llama](../oss-repo-guides/vllm/components/vllm-model-family-llama.md) — explains the 1 source file linked from this page as part of its full component ledger of 3 tracked files.
