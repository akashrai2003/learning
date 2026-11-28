# Week 32: Architecture breadth and one focused model port

Days 218–224 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Architecture dossier and one verified adaptation.

**Prerequisite:** Pass the relevant gates from [week 31](week-31.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-218"></a>

## Day 218 — MoE routing

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I13 — Module 13 — Mixture of Experts](../originals/inference-engineering-curriculum/modules/13-mixture-of-experts.md). Focus on moe routing, using the task below to select the relevant subsection.

**External entry:** [“Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer”](https://arxiv.org/abs/1701.06538). See [resource verification notes](../RESOURCES.md).

**Do:** Implement a tiny top-k expert router and inspect capacity/load distribution.

**Done when:** Routing weights and expert output recombination match a hand example.

**Career block:** Recall one coding or debugging pattern relevant to architecture boundaries; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-218.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-219"></a>

## Day 219 — Multimodal contracts

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I15 — Module 15 — Multimodal Inference](../originals/inference-engineering-curriculum/modules/15-multimodal-inference.md); [P27 — Module 27 — Multimodal Models and Processors](../originals/pytorch-systems-and-deployment-curriculum/modules/27-multimodal-models-and-processors.md). Focus on multimodal contracts, using the task below to select the relevant subsection.

**External entry:** [“Learning Transferable Visual Models From Natural Language Supervision”](https://arxiv.org/abs/2103.00020). See [resource verification notes](../RESOURCES.md).

**Do:** Trace one supported model's processor, placeholder tokens and embedding boundary.

**Done when:** Record exact shapes; a source walk is not a completed multimodal implementation.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to architecture boundaries. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-219.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-220"></a>

## Day 220 — Recurrent and hybrid state

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I16 — Module 16 — SSM, Recurrent, and Hybrid Models](../originals/inference-engineering-curriculum/modules/16-ssm-recurrent-and-hybrid-models.md). Focus on recurrent and hybrid state, using the task below to select the relevant subsection.

**External entry:** [“Mamba: Linear-Time Sequence Modeling with Selective State Spaces”](https://arxiv.org/abs/2312.00752). See [resource verification notes](../RESOURCES.md).

**Do:** Compare attention KV state with one SSM/recurrent model's documented state interface.

**Done when:** Write a reset/update contract and a small state-size calculation.

**Career block:** Add one verified architecture boundaries observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-220.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-221"></a>

## Day 221 — Vision/audio survey

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P25 — Module 25 — Torchvision and Vision Model Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/25-torchvision-and-vision-model-engineering.md); [P26 — Module 26 — TorchAudio, TorchCodec, and Streaming Audio](../originals/pytorch-systems-and-deployment-curriculum/modules/26-torchaudio-and-streaming-audio.md). Focus on vision/audio survey, using the task below to select the relevant subsection.

**External entry:** [Torchvision docs](https://docs.pytorch.org/vision/stable/). See [resource verification notes](../RESOURCES.md).

**Do:** Compare a vision preprocessing path and streaming-audio boundary from canonical examples.

**Done when:** List batching, normalization and streaming-state requirements; full apps are deferred.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-221.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-222"></a>

## Day 222 — Focused adaptation

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I17 — Module 17 — Modern Model Architecture Forensics](../originals/inference-engineering-curriculum/modules/17-modern-model-architecture-forensics.md); [P27 — Module 27 — Multimodal Models and Processors](../originals/pytorch-systems-and-deployment-curriculum/modules/27-multimodal-models-and-processors.md). Focus on focused adaptation, using the task below to select the relevant subsection.

**External entry:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762). See [resource verification notes](../RESOURCES.md).

**Do:** Adapt one compatible configuration or input boundary in the reference model; choose a small verified change.

**Done when:** Intermediate and final outputs agree with the chosen reference for the supported subset.

**Career block:** Explain architecture boundaries aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-222.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-223"></a>

## Day 223 — Model-port dossier

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [I17 — Module 17 — Modern Model Architecture Forensics](../originals/inference-engineering-curriculum/modules/17-modern-model-architecture-forensics.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on model-port dossier, using the task below to select the relevant subsection.

**External entry:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762). See [resource verification notes](../RESOURCES.md).

**Do:** Document configuration, checkpoint mapping, unsupported ops, quality and resource impact.

**Done when:** Do not describe a config inspection alone as a full production model port.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use architecture boundaries as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-223.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain how model differences affect state, shapes and runtime support. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-224"></a>

## Day 224 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain how model differences affect state, shapes and runtime support.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 13 — Mixture of Experts](<../originals/inference-engineering-curriculum/modules/13-mixture-of-experts.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/fused_moe/layer.py:L91-L117](../../OSS/vllm/vllm/model_executor/layers/fused_moe/layer.py#L91-L117) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/fused_moe/layer.py#L91-L117).
  This implementation ties the mathematical top-k router to expert dispatch and return ordering. Check how inactive experts and grouped routing change the work performed.
- **[Module 15 — Multimodal Inference](<../originals/inference-engineering-curriculum/modules/15-multimodal-inference.md#local-source-walk>)** → [sglang/python/sglang/srt/managers/io_struct.py:L216-L242](../../OSS/sglang/python/sglang/srt/managers/io_struct.py#L216-L242) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/io_struct.py#L216-L242).
  The request schema makes image, video, and audio payloads explicit before scheduling. Trace how modality fields and normalized batch shapes reach the model worker.
- **[Module 27 — Multimodal Models and Processors](<../originals/pytorch-systems-and-deployment-curriculum/modules/27-multimodal-models-and-processors.md#local-source-walk>)** → [transformers/src/transformers/models/llava/modeling_llava.py:L250-L276](../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L250-L276) · [pinned upstream `e5bbd1d6fe33`](https://github.com/huggingface/transformers/blob/e5bbd1d6fe33295fa200d34dabfbc20579d249cf/src/transformers/models/llava/modeling_llava.py#L250-L276).
  This multimodal model joins image features with a language-model sequence. Trace processor-produced inputs, image-token expansion, and the point where visual embeddings enter the text model.
- **[Module 16 — SSM, Recurrent, and Hybrid Models](<../originals/inference-engineering-curriculum/modules/16-ssm-recurrent-and-hybrid-models.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/mamba/mamba_mixer2.py:L269-L295](../../OSS/vllm/vllm/model_executor/layers/mamba/mamba_mixer2.py#L269-L295) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/mamba/mamba_mixer2.py#L269-L295).
  This recurrent/SSM mixer carries state across sequence chunks rather than storing a full attention matrix. Identify state initialization, update, and reset boundaries.
- **[Module 25 — Torchvision and Vision Model Engineering](<../originals/pytorch-systems-and-deployment-curriculum/modules/25-torchvision-and-vision-model-engineering.md#local-source-walk>)** → [pytorch/torch/nn/modules/conv.py:L384-L410](../../OSS/pytorch/torch/nn/modules/conv.py#L384-L410) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/conv.py#L384-L410).
  `Conv2d` specifies the tensor, weight, bias, stride, padding, dilation, and groups contract used by vision models; follow its forward call into the functional and native operator path.
- **[Module 26 — TorchAudio, TorchCodec, and Streaming Audio](<../originals/pytorch-systems-and-deployment-curriculum/modules/26-torchaudio-and-streaming-audio.md#local-source-walk>)** → [pytorch/torch/nn/modules/rnn.py:L44-L70](../../OSS/pytorch/torch/nn/modules/rnn.py#L44-L70) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/rnn.py#L44-L70).
  The recurrent module stores hidden-state and sequence-layout behavior. Use it to reason about state carried across chunks in streaming audio models.
- **[Module 17 — Modern Model Architecture Forensics](<../originals/inference-engineering-curriculum/modules/17-modern-model-architecture-forensics.md#local-source-walk>)** → [vllm/vllm/model_executor/models/registry.py:L1265-L1291](../../OSS/vllm/vllm/model_executor/models/registry.py#L1265-L1291) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/models/registry.py#L1265-L1291).
  The model registry maps architecture names to implementations and exposes support/inspection hooks. Trace how checkpoint metadata selects a model class.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 281 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [SGLang](../oss-repo-guides/sglang/README.md)
- [SRT managers](../oss-repo-guides/sglang/components/srt-managers.md) — explains the 1 source file linked from this page as part of its full component ledger of 70 tracked files.

### [Transformers](../oss-repo-guides/transformers/README.md)
- [Llava model family](../oss-repo-guides/transformers/components/model-families-llava.md) — explains the 1 source file linked from this page as part of its full component ledger of 13 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Model Executor / Layers / Fused Moe](../oss-repo-guides/vllm/components/vllm-model-executor-layers-fused-moe-direct-files.md) — explains the 1 source file linked from this page as part of its full component ledger of 31 tracked files.
- [Vllm / Model Executor / Layers / Mamba](../oss-repo-guides/vllm/components/vllm-model-executor-layers-mamba.md) — explains the 1 source file linked from this page as part of its full component ledger of 77 tracked files.
- [vLLM model family: Registry](../oss-repo-guides/vllm/components/vllm-model-family-registry.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.
