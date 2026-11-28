# Week 14: TorchAO, advanced quantization and low-bit limits

Days 092–098 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** One supported framework quantization workflow and comparison memo.

**Prerequisite:** Pass the relevant gates from [week 13](week-13.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-092"></a>

## Day 092 — TorchAO workflow

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P24 — Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md); [I28 — Module 28 — Quantized Kernel and System Integration](../originals/inference-engineering-curriculum/modules/28-quantized-kernel-and-system-integration.md). Focus on torchao workflow, using the task below to select the relevant subsection.

**External entry:** [TorchAO documentation](https://docs.pytorch.org/ao/stable/index.html). See [resource verification notes](../RESOURCES.md).

**Do:** Quantize a supported small layer/model using the version-matched TorchAO guide; inspect the resulting tensor/config.

**Done when:** Record the actual dispatch and any fallback rather than assuming acceleration.

**Career block:** Repeat one coding exercise under a shorter time limit. Use the [career reference](../originals/ai-career-acceleration/weeks/week-14.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-092.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-093"></a>

## Day 093 — GPTQ and AWQ comparison

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I22 — Module 22 — GPTQ and Approximate Second-Order PTQ](../originals/inference-engineering-curriculum/modules/22-gptq-second-order-ptq.md); [I23 — Module 23 — AWQ: Activation-Aware Weight Quantization](../originals/inference-engineering-curriculum/modules/23-awq-activation-aware-quantization.md). Focus on gptq and awq comparison, using the task below to select the relevant subsection.

**External entry:** [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323). See [resource verification notes](../RESOURCES.md).

**Do:** Read the objective and core mechanism of each method; reproduce one tiny rescaling or error-compensation example.

**Done when:** Explain the different use of calibration information; full solvers are extensions.

**Career block:** Act on an interview/application next step. Use the [career reference](../originals/ai-career-acceleration/weeks/week-14.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-093.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-094"></a>

## Day 094 — Codebooks

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I24 — Module 24 — Low-Bit Formats: NF4, Codebooks, and GGUF](../originals/inference-engineering-curriculum/modules/24-low-bit-formats-nf4-codebooks-and-gguf.md). Focus on codebooks, using the task below to select the relevant subsection.

**External entry:** [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314). See [resource verification notes](../RESOURCES.md).

**Do:** Compare uniform INT4 and a small nonuniform codebook on the same synthetic distribution.

**Done when:** Account for codebook and scale overhead and state the distribution assumption.

**Career block:** Draft a methods note about a controlled rerun. Use the [career reference](../originals/ai-career-acceleration/weeks/week-14.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-094.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-095"></a>

## Day 095 — FP8 and FP4

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I25 — Module 25 — FP8 Training and Inference](../originals/inference-engineering-curriculum/modules/25-fp8-training-and-inference.md); [I26 — Module 26 — Microscaling, MXFP4, and NVFP4](../originals/inference-engineering-curriculum/modules/26-microscaling-mxfp4-and-nvfp4.md). Focus on fp8 and fp4, using the task below to select the relevant subsection.

**External entry:** [FP8 Formats for Deep Learning](https://arxiv.org/abs/2209.05433). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect format ranges and scaling; emulate one rounding example if native support is unavailable.

**Done when:** Label emulation clearly and make no native-throughput claim from it.

**Career block:** Collect missing terms only for any real offer or active process. Use the [career reference](../originals/ai-career-acceleration/weeks/week-14.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-095.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-096"></a>

## Day 096 — KV precision

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I27 — Module 27 — KV-Cache Quantization](../originals/inference-engineering-curriculum/modules/27-kv-cache-quantization.md); [I12 — Module 12 — MQA, GQA, and the KV Cache](../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md). Focus on kv precision, using the task below to select the relevant subsection.

**External entry:** [KIVI](https://arxiv.org/abs/2402.02750). See [resource verification notes](../RESOURCES.md).

**Do:** Quantize a small cache fixture and compare cached logits at two lengths.

**Done when:** Separate cache-memory savings from quality and conversion overhead.

**Career block:** Practice an ownership/incident follow-up question. Use the [career reference](../originals/ai-career-acceleration/weeks/week-14.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-096.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-097"></a>

## Day 097 — Quantization gate

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P24 — Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on quantization gate, using the task below to select the relevant subsection.

**External entry:** [TorchAO documentation](https://docs.pytorch.org/ao/stable/index.html). See [resource verification notes](../RESOURCES.md).

**Do:** Select one supported quantization path for the flagship and preserve the float baseline.

**Done when:** Explain the chosen accuracy, size and latency tradeoff with evidence.

**Career block:** Polish one evidence artifact and run a mock; avoid starting a new project. Use the [career reference](../originals/ai-career-acceleration/weeks/week-14.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-097.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Defend a format choice from measured evidence. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-098"></a>

## Day 098 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Defend a format choice from measured evidence.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](<../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md#local-source-walk>)** → [pytorch/torch/ao/quantization/quantize_fx.py:L250-L276](../../OSS/pytorch/torch/ao/quantization/quantize_fx.py#L250-L276) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/ao/quantization/quantize_fx.py#L250-L276).
  FX preparation inserts observers or fake-quant modules around graph operations. Trace which graph nodes are annotated and which calibration statistics later control conversion.
- **[Module 28 — Quantized Kernel and System Integration](<../originals/inference-engineering-curriculum/modules/28-quantized-kernel-and-system-integration.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/base_config.py:L117-L143](../../OSS/vllm/vllm/model_executor/layers/quantization/base_config.py#L117-L143) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/base_config.py#L117-L143).
  This boundary chooses a per-layer quantization method from model metadata and hardware capabilities. Trace fallback behavior instead of assuming a format name implies one kernel.
- **[Module 22 — GPTQ and Approximate Second-Order PTQ](<../originals/inference-engineering-curriculum/modules/22-gptq-second-order-ptq.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/auto_gptq.py:L100-L126](../../OSS/vllm/vllm/model_executor/layers/quantization/auto_gptq.py#L100-L126) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/auto_gptq.py#L100-L126).
  GPTQ loading connects serialized second-order quantization metadata to packed linear layers. Identify group size, zero points, and the dequantize/GEMM boundary.
- **[Module 23 — AWQ: Activation-Aware Weight Quantization](<../originals/inference-engineering-curriculum/modules/23-awq-activation-aware-quantization.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/auto_awq.py:L172-L198](../../OSS/vllm/vllm/model_executor/layers/quantization/auto_awq.py#L172-L198) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/auto_awq.py#L172-L198).
  Follow the AWQ config into its linear method to see how checkpoint packing and kernel capability determine the actual inference path.
- **[Module 24 — Low-Bit Formats: NF4, Codebooks, and GGUF](<../originals/inference-engineering-curriculum/modules/24-low-bit-formats-nf4-codebooks-and-gguf.md#local-source-walk>)** → [llama.cpp/src/llama-model-loader.cpp:L1729-L1755](../../OSS/llama.cpp/src/llama-model-loader.cpp#L1729-L1755) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model-loader.cpp#L1729-L1755).
  The model loader reads GGUF metadata and tensor records before architecture-specific graph construction. Trace one tensor name from file metadata to its in-memory tensor.
- **[Module 25 — FP8 Training and Inference](<../originals/inference-engineering-curriculum/modules/25-fp8-training-and-inference.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/fp8.py:L88-L114](../../OSS/vllm/vllm/model_executor/layers/quantization/fp8.py#L88-L114) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/fp8.py#L88-L114).
  The FP8 path applies format-specific scales and chooses compatible kernels. Record scale granularity, activation/weight dtype, and the fallback decision.
- **[Module 26 — Microscaling, MXFP4, and NVFP4](<../originals/inference-engineering-curriculum/modules/26-microscaling-mxfp4-and-nvfp4.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/mxfp4.py:L52-L78](../../OSS/vllm/vllm/model_executor/layers/quantization/mxfp4.py#L52-L78) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/mxfp4.py#L52-L78).
  MXFP4 code makes microscaling metadata and low-bit packing concrete. Trace scale blocks with packed values and verify which hardware/backend paths are enabled.
- **[Module 27 — KV-Cache Quantization](<../originals/inference-engineering-curriculum/modules/27-kv-cache-quantization.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/kv_cache.py:L41-L67](../../OSS/vllm/vllm/model_executor/layers/quantization/kv_cache.py#L41-L67) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/kv_cache.py#L41-L67).
  KV-cache quantization is a separate policy from weight quantization. Follow key/value scale creation and cache write/read so accuracy and memory claims stay tied to the same format.
- **[Module 12 — MQA, GQA, and the KV Cache](<../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md#local-source-walk>)** → [vllm/vllm/v1/core/kv_cache_manager.py:L128-L154](../../OSS/vllm/vllm/v1/core/kv_cache_manager.py#L128-L154) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/kv_cache_manager.py#L128-L154).
  The KV manager maps request progress to physical cache blocks. Trace allocation, append, and free operations while distinguishing logical token positions from physical storage.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Src Model Loading GGUF And Vocabulary](../oss-repo-guides/llama.cpp/components/src-model-loading-gguf-and-vocabulary.md) — explains the 1 source file linked from this page as part of its full component ledger of 6 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 082: torch / ao, autograd, backends, compiler, more](../oss-repo-guides/pytorch/components/082-torch-ao-autograd-backends-compiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 273 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Model Executor / Layers / Quantization](../oss-repo-guides/vllm/components/vllm-model-executor-layers-quantization-direct-files.md) — explains the 6 source files linked from this page as part of its full component ledger of 19 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
