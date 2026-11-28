# Week 11: INT8 quantization and calibration

Days 071–077 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Scalar quantizer and calibration/evaluation matrix.

**Prerequisite:** Pass the relevant gates from [week 10](week-10.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-071"></a>

## Day 071 — Affine quantization

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I18 — Module 18 — Quantization Fundamentals](../originals/inference-engineering-curriculum/modules/18-quantization-fundamentals.md). Focus on affine quantization, using the task below to select the relevant subsection.

**External entry:** [Integer-Arithmetic-Only Inference](https://arxiv.org/abs/1712.05877). See [resource verification notes](../RESOURCES.md).

**Do:** Derive scale and zero point; implement scalar quantize/dequantize with a defined constant-range policy.

**Done when:** Test zero, constants, clipping and signed-range conventions.

**Career block:** Practice one weak coding pattern with a new example. Use the [career reference](../originals/ai-career-acceleration/weeks/week-11.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-071.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-072"></a>

## Day 072 — Calibration

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I19 — Module 19 — Calibration, Error Metrics, and Evaluation](../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md); [I20 — Module 20 — INT8: Static, Dynamic, and SmoothQuant](../originals/inference-engineering-curriculum/modules/20-int8-static-dynamic-and-smoothquant.md). Focus on calibration, using the task below to select the relevant subsection.

**External entry:** [ACIQ: Analytical Clipping for Integer Quantization](https://arxiv.org/abs/1810.05723). See [resource verification notes](../RESOURCES.md).

**Do:** Compare min/max calibration with a simple clipping choice on representative inputs.

**Done when:** Keep calibration and held-out evaluation samples separate.

**Career block:** Apply or follow up manually using current eligibility information. Use the [career reference](../originals/ai-career-acceleration/weeks/week-11.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-072.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-073"></a>

## Day 073 — Granularity

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I18 — Module 18 — Quantization Fundamentals](../originals/inference-engineering-curriculum/modules/18-quantization-fundamentals.md); [P24 — Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md). Focus on granularity, using the task below to select the relevant subsection.

**External entry:** [Integer-Arithmetic-Only Inference](https://arxiv.org/abs/1712.05877). See [resource verification notes](../RESOURCES.md).

**Do:** Implement per-tensor and per-channel quantization for one linear layer.

**Done when:** Broadcast axes and reconstructed weights match the written format contract.

**Career block:** Write a source-level explanation linked to an actual code path. Use the [career reference](../originals/ai-career-acceleration/weeks/week-11.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-073.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-074"></a>

## Day 074 — Activation outliers

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I20 — Module 20 — INT8: Static, Dynamic, and SmoothQuant](../originals/inference-engineering-curriculum/modules/20-int8-static-dynamic-and-smoothquant.md). Focus on activation outliers, using the task below to select the relevant subsection.

**External entry:** [SmoothQuant: Accurate and Efficient PTQ for LLMs](https://arxiv.org/abs/2211.10438). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect outlier channels and derive the rescaling identity used by SmoothQuant on a tiny layer.

**Done when:** The full-precision rescaling preserves outputs before quantization.

**Career block:** Maintain the contribution reproduction and its pinned revision. Use the [career reference](../originals/ai-career-acceleration/weeks/week-11.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-074.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-075"></a>

## Day 075 — Quality versus size

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I19 — Module 19 — Calibration, Error Metrics, and Evaluation](../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on quality versus size, using the task below to select the relevant subsection.

**External entry:** [ACIQ: Analytical Clipping for Integer Quantization](https://arxiv.org/abs/1810.05723). See [resource verification notes](../RESOURCES.md).

**Do:** Measure layer error, serialized bytes and held-out quality for the INT8 experiment.

**Done when:** Do not infer speed or model quality from weight MSE alone.

**Career block:** Rehearse a performance interview using the latency/quality baseline. Use the [career reference](../originals/ai-career-acceleration/weeks/week-11.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-075.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-076"></a>

## Day 076 — INT8 gate

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [E12 — Week 12: INT8 quantization and quality evaluation](../originals/edge-inference-roadmap/weeks/week-12.md); [I20 — Module 20 — INT8: Static, Dynamic, and SmoothQuant](../originals/inference-engineering-curriculum/modules/20-int8-static-dynamic-and-smoothquant.md). Focus on int8 gate, using the task below to select the relevant subsection.

**External entry:** [ggml source and quantization implementation](https://github.com/ggml-org/llama.cpp/tree/master/ggml). See [resource verification notes](../RESOURCES.md).

**Do:** Record a reproducible comparison and reconstruct qparams by hand for one vector.

**Done when:** Explain every scale, zero point and accumulation dtype.

**Career block:** Run a mock and refine the strongest case study for a real target role. Use the [career reference](../originals/ai-career-acceleration/weeks/week-11.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-076.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain qparams and separate calibration data from evaluation data. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-077"></a>

## Day 077 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain qparams and separate calibration data from evaluation data.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 18 — Quantization Fundamentals](<../originals/inference-engineering-curriculum/modules/18-quantization-fundamentals.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml-quants.c:L106-L132](../../OSS/llama.cpp/ggml/src/ggml-quants.c#L106-L132) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-quants.c#L106-L132).
  Use the reference block quantizer to connect scale selection and integer packing to the format’s error and storage calculations.
- **[Module 19 — Calibration, Error Metrics, and Evaluation](<../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/base_config.py:L117-L143](../../OSS/vllm/vllm/model_executor/layers/quantization/base_config.py#L117-L143) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/base_config.py#L117-L143).
  A quantization config translates checkpoint metadata into layer methods and capabilities. Follow config validation before any low-level kernel is chosen.
- **[Module 20 — INT8: Static, Dynamic, and SmoothQuant](<../originals/inference-engineering-curriculum/modules/20-int8-static-dynamic-and-smoothquant.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/input_quant_fp8.py:L79-L105](../../OSS/vllm/vllm/model_executor/layers/quantization/input_quant_fp8.py#L79-L105) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/input_quant_fp8.py#L79-L105).
  This runtime activation-quantization path is a useful contrast with offline SmoothQuant: inspect where scales are computed/applied and what information must be calibrated ahead of time.
- **[Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](<../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md#local-source-walk>)** → [pytorch/torch/ao/quantization/quantize_fx.py:L250-L276](../../OSS/pytorch/torch/ao/quantization/quantize_fx.py#L250-L276) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/ao/quantization/quantize_fx.py#L250-L276).
  FX preparation inserts observers or fake-quant modules around graph operations. Trace which graph nodes are annotated and which calibration statistics later control conversion.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.
- **[Week 12: INT8 quantization and quality evaluation](<../originals/edge-inference-roadmap/weeks/week-12.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml-quants.c:L269-L295](../../OSS/llama.cpp/ggml/src/ggml-quants.c#L269-L295) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-quants.c#L269-L295).
  The Q8 reference quantizer shows block scales and integer rounding. Compute a small block by hand and compare its reconstruction error with the measured metric.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML Quantization Reference And Types](../oss-repo-guides/llama.cpp/components/ggml-quantization-reference-and-types.md) — explains the 1 source file linked from this page as part of its full component ledger of 2 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 082: torch / ao, autograd, backends, compiler, more](../oss-repo-guides/pytorch/components/082-torch-ao-autograd-backends-compiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 273 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Model Executor / Layers / Quantization](../oss-repo-guides/vllm/components/vllm-model-executor-layers-quantization-direct-files.md) — explains the 2 source files linked from this page as part of its full component ledger of 19 tracked files.
