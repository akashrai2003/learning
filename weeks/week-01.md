# Week 01: Reproducible lab and a useful serving baseline

Days 001–007 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Environment manifest, one request record, C++ executable.

**Prerequisite:** Complete the diagnostic in [START_HERE.md](../START_HERE.md).

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-001"></a>

## Day 001 — Map the system

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P01 — Module 01 — Systems Workflow for PyTorch](../originals/pytorch-systems-and-deployment-curriculum/modules/01-systems-workflow-for-pytorch.md); [P02 — Module 02 — Reproducible Python, CUDA, and Packaging](../originals/pytorch-systems-and-deployment-curriculum/modules/02-reproducible-python-cuda-and-packaging.md); [I01 — Module 01 — The Inference System Map](../originals/inference-engineering-curriculum/modules/01-inference-system-map.md). Focus on map the system, using the task below to select the relevant subsection.

**External entry:** [PyTorch foundations](https://docs.pytorch.org/tutorials/beginner/basics/intro.html). See [resource verification notes](../RESOURCES.md).

**Do:** Draw your current request path and record OS, Python, compiler, RAM, GPU and available phone; create the lab folders described in PROJECTS.md.

**Done when:** Explain model, framework, runtime and hardware boundaries without notes.

**Career block:** List target roles and existing evidence; choose two role families. Use the [career reference](../originals/ai-career-acceleration/weeks/week-01.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-001.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-002"></a>

## Day 002 — First native program

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E01 — Week 01: First C++ programs and an Android baseline](../originals/edge-inference-roadmap/weeks/week-01.md); [P03 — Module 03 — Python Performance and Data Model](../originals/pytorch-systems-and-deployment-curriculum/modules/03-python-performance-and-data-model.md). Focus on first native program, using the task below to select the relevant subsection.

**External entry:** [C++ language curriculum](https://www.learncpp.com/). See [resource verification notes](../RESOURCES.md).

**Do:** Compile a C++ executable with functions and typed inputs; calculate model-weight bytes from parameter count and precision.

**Done when:** Check a hand-calculated example and reject a negative input.

**Career block:** Draft one experience bullet supported by a concrete example. Use the [career reference](../originals/ai-career-acceleration/weeks/week-01.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-002.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-003"></a>

## Day 003 — Measurement contract

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on measurement contract, using the task below to select the relevant subsection.

**External entry:** [PyTorch testing overview](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md#testing). See [resource verification notes](../RESOURCES.md).

**Do:** Define request start, first output, completion and error fields; write a Python runner against one existing runtime or a small recorded fixture.

**Done when:** Keep one timeout or malformed response as an explicit failed record.

**Career block:** Draft a second resume variant for platform/backend AI roles. Use the [career reference](../originals/ai-career-acceleration/weeks/week-01.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-003.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-004"></a>

## Day 004 — Pin the baseline

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P06 — Module 06 — Framework Landscape and Interoperability](../originals/pytorch-systems-and-deployment-curriculum/modules/06-framework-landscape-and-interoperability.md); [I02 — Module 02 — Reproducible Stack and Toolchain](../originals/inference-engineering-curriculum/modules/02-reproducible-stack-and-toolchain.md). Focus on pin the baseline, using the task below to select the relevant subsection.

**External entry:** [torch.export](https://docs.pytorch.org/docs/stable/export.html). See [resource verification notes](../RESOURCES.md).

**Do:** Choose one already workable runtime and a small public model; record revisions and run three fixed prompts or document the precise installation blocker.

**Done when:** Another shell can find the exact command, assets and versions.

**Career block:** Update the profile headline/about draft using verified experience. Use the [career reference](../originals/ai-career-acceleration/weeks/week-01.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-004.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-005"></a>

## Day 005 — Repeatability

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E01 — Week 01: First C++ programs and an Android baseline](../originals/edge-inference-roadmap/weeks/week-01.md); [P15 — Module 15 — Randomness, Determinism, and Reproducibility](../originals/pytorch-systems-and-deployment-curriculum/modules/15-randomness-determinism-and-reproducibility.md). Focus on repeatability, using the task below to select the relevant subsection.

**External entry:** [C++ language curriculum](https://www.learncpp.com/). See [resource verification notes](../RESOURCES.md).

**Do:** Add configuration and seed fields to the runner; compare fresh-process and already-loaded request paths.

**Done when:** State which caches were controlled and which were not.

**Career block:** Choose the baseline report as the first portfolio artifact. Use the [career reference](../originals/ai-career-acceleration/weeks/week-01.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-005.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-006"></a>

## Day 006 — Baseline report

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on baseline report, using the task below to select the relevant subsection.

**External entry:** [PyTorch testing overview](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md#testing). See [resource verification notes](../RESOURCES.md).

**Do:** Save raw records and a one-page report; make a minimal README explaining one successful run and one failure.

**Done when:** A reader can regenerate the summary from saved raw data; no speed claim without measurements.

**Career block:** Screen two current roles for geography and fit; manually prepare or send one application if appropriate. Use the [career reference](../originals/ai-career-acceleration/weeks/week-01.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-006.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Reproduce one request or an explicit unavailable-runtime record from a fresh shell. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-007"></a>

## Day 007 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Reproduce one request or an explicit unavailable-runtime record from a fresh shell.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 01 — Systems Workflow for PyTorch](<../originals/pytorch-systems-and-deployment-curriculum/modules/01-systems-workflow-for-pytorch.md#local-source-walk>)** → [pytorch/torch/__init__.py:L2620-L2646](../../OSS/pytorch/torch/__init__.py#L2620-L2646) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/__init__.py#L2620-L2646).
  The package bootstrap makes the Python-to-native boundary visible: trace how the public `torch` namespace loads its compiled core before operators and subpackages are used.
- **[Module 02 — Reproducible Python, CUDA, and Packaging](<../originals/pytorch-systems-and-deployment-curriculum/modules/02-reproducible-python-cuda-and-packaging.md#local-source-walk>)** → [pytorch/setup.py:L46-L64](../../OSS/pytorch/setup.py#L46-L64) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/setup.py#L46-L64).
  The build entry point turns platform and environment choices into a reproducible package build; follow its setup helpers to see where Python packaging hands off to CMake and native compilation.
- **[Module 01 — The Inference System Map](<../originals/inference-engineering-curriculum/modules/01-inference-system-map.md#local-source-walk>)** → [vllm/vllm/v1/engine/async_llm.py:L100-L126](../../OSS/vllm/vllm/v1/engine/async_llm.py#L100-L126) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/engine/async_llm.py#L100-L126).
  The async engine is a useful system map: follow request admission, engine-core handoff, scheduling, model execution, and streamed results as separate ownership boundaries.
- **[Week 01: First C++ programs and an Android baseline](<../originals/edge-inference-roadmap/weeks/week-01.md#local-source-walk>)** → [llama.cpp/ggml/include/ggml.h:L214-L240](../../OSS/llama.cpp/ggml/include/ggml.h#L214-L240) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml.h#L214-L240).
  Start at GGML’s public tensor structure: note how a C API exposes shape, type, and ownership information that a first C++ program will later call into.
- **[Module 03 — Python Performance and Data Model](<../originals/pytorch-systems-and-deployment-curriculum/modules/03-python-performance-and-data-model.md#local-source-walk>)** → [pytorch/torch/_tensor.py:L98-L124](../../OSS/pytorch/torch/_tensor.py#L98-L124) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_tensor.py#L98-L124).
  The Python tensor wrapper defines Python data-model and dispatch behavior around the native Tensor implementation; connect a Python operation to the ATen call it ultimately reaches.
- **[Module 05 — Testing, Debugging, and Benchmark Discipline](<../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  `assert_close` encodes dtype, device, tolerance, and mismatch-reporting rules; compare those rules with the module’s correctness contract before trusting a benchmark.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 06 — Framework Landscape and Interoperability](<../originals/pytorch-systems-and-deployment-curriculum/modules/06-framework-landscape-and-interoperability.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  The export entry point captures a callable into a portable graph program. Follow the input constraints and returned program object to separate eager execution from captured execution.
- **[Module 02 — Reproducible Stack and Toolchain](<../originals/inference-engineering-curriculum/modules/02-reproducible-stack-and-toolchain.md#local-source-walk>)** → [vllm/vllm/entrypoints/cli/collect_env.py:L20-L38](../../OSS/vllm/vllm/entrypoints/cli/collect_env.py#L20-L38) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/entrypoints/cli/collect_env.py#L20-L38).
  Environment collection records the runtime assumptions behind a result. Connect each reported version and device field to the feature-selection code that consumes it.
- **[Module 15 — Randomness, Determinism, and Reproducibility](<../originals/pytorch-systems-and-deployment-curriculum/modules/15-randomness-determinism-and-reproducibility.md#local-source-walk>)** → [pytorch/torch/random.py:L45-L71](../../OSS/pytorch/torch/random.py#L45-L71) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/random.py#L45-L71).
  Seeding fans out to framework generators rather than making every external input deterministic. Follow the generator state APIs and record which random source each experiment controls.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML Public Headers](../oss-repo-guides/llama.cpp/components/ggml-public-headers.md) — explains the 1 source file linked from this page as part of its full component ledger of 22 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 031: repository root / direct files, .agents](../oss-repo-guides/pytorch/components/031-repository-root-direct-files-agents.md) — explains the 1 source file linked from this page as part of its full component ledger of 85 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 3 source files linked from this page as part of its full component ledger of 226 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / Entrypoints / Cli](../oss-repo-guides/vllm/components/vllm-entrypoints-cli.md) — explains the 1 source file linked from this page as part of its full component ledger of 21 tracked files.
- [Vllm / V1 / Engine](../oss-repo-guides/vllm/components/vllm-v1-engine.md) — explains the 1 source file linked from this page as part of its full component ledger of 15 tracked files.
