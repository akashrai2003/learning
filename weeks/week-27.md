# Week 27: DDP, sharding and failure recovery

Days 183–189 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Tiny distributed training check and reliability dossier.

**Prerequisite:** Pass the relevant gates from [week 26](week-26.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-183"></a>

## Day 183 — DDP baseline

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P44 — Module 44 — DistributedDataParallel](../originals/pytorch-systems-and-deployment-curriculum/modules/44-distributed-data-parallel.md). Focus on ddp baseline, using the task below to select the relevant subsection.

**External entry:** [DDP API](https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html). See [resource verification notes](../RESOURCES.md).

**Do:** Run a tiny two-process CPU DDP example if available and compare one controlled update with a single-process reference.

**Done when:** Account for global batch size and reduction semantics.

**Career block:** Recall one coding or debugging pattern relevant to failure recovery; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-183.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-184"></a>

## Day 184 — FSDP survey

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P45 — Module 45 — FSDP and Sharded Training](../originals/pytorch-systems-and-deployment-curriculum/modules/45-fsdp-and-sharded-training.md). Focus on fsdp survey, using the task below to select the relevant subsection.

**External entry:** [FSDP API](https://docs.pytorch.org/docs/stable/fsdp.html). See [resource verification notes](../RESOURCES.md).

**Do:** Calculate parameter, gradient and optimizer-state memory for replicated and sharded cases.

**Done when:** Keep paper estimates separate from an actual FSDP run.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to failure recovery. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-184.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-185"></a>

## Day 185 — Parallelism decisions

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P47 — Module 47 — Tensor, Pipeline, Context, and Expert Parallelism](../originals/pytorch-systems-and-deployment-curriculum/modules/47-tensor-pipeline-context-and-expert-parallelism.md). Focus on parallelism decisions, using the task below to select the relevant subsection.

**External entry:** [PyTorch tensor parallel API](https://docs.pytorch.org/docs/stable/distributed.tensor.parallel.html). See [resource verification notes](../RESOURCES.md).

**Do:** Compare tensor, pipeline, context and expert parallelism for two stated workloads.

**Done when:** Name communication and balance costs, not only memory savings.

**Career block:** Add one verified failure recovery observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-185.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-186"></a>

## Day 186 — Checkpoint recovery

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P48 — Module 48 — Distributed Checkpointing, Elasticity, and Reliability](../originals/pytorch-systems-and-deployment-curriculum/modules/48-distributed-checkpointing-elasticity-and-reliability.md); [P16 — Module 16 — Serialization, Checkpoints, and Model Artifacts](../originals/pytorch-systems-and-deployment-curriculum/modules/16-serialization-checkpoints-and-model-artifacts.md). Focus on checkpoint recovery, using the task below to select the relevant subsection.

**External entry:** [Distributed checkpointing](https://docs.pytorch.org/docs/stable/distributed.checkpoint.html). See [resource verification notes](../RESOURCES.md).

**Do:** Interrupt a small local/distributed job at a safe checkpoint boundary and resume from committed state.

**Done when:** Reject incomplete artifacts and compare resumed outputs.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-186.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-187"></a>

## Day 187 — Topology inspection

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P49 — Module 49 — NCCL, Topology, Profiling, and Communication Performance](../originals/pytorch-systems-and-deployment-curriculum/modules/49-nccl-topology-profiling-and-communication-performance.md). Focus on topology inspection, using the task below to select the relevant subsection.

**External entry:** [NCCL user guide](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect NCCL documentation and an available trace or your CPU collective timings.

**Done when:** Label backend limitations; no fabricated NCCL/GPU result.

**Career block:** Explain failure recovery aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-187.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-188"></a>

## Day 188 — Distributed dossier

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P50 — Module 50 — Training–Serving Parallelism Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on distributed dossier, using the task below to select the relevant subsection.

**External entry:** [vLLM distributed serving](https://github.com/vllm-project/vllm). See [resource verification notes](../RESOURCES.md).

**Do:** Explain one inference deployment decision using workload, memory, topology and recovery needs.

**Done when:** Full multi-node training remains a later branch unless hardware and time are available.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use failure recovery as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-188.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain state ownership and recover a deliberately interrupted job. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-189"></a>

## Day 189 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain state ownership and recover a deliberately interrupted job.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 44 — DistributedDataParallel](<../originals/pytorch-systems-and-deployment-curriculum/modules/44-distributed-data-parallel.md#local-source-walk>)** → [pytorch/torch/nn/parallel/distributed.py:L461-L487](../../OSS/pytorch/torch/nn/parallel/distributed.py#L461-L487) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/parallel/distributed.py#L461-L487).
  DDP synchronizes gradient buckets through reducer hooks during backward. Follow parameter registration, bucket construction, and the reducer’s communication boundary.
- **[Module 45 — FSDP and Sharded Training](<../originals/pytorch-systems-and-deployment-curriculum/modules/45-fsdp-and-sharded-training.md#local-source-walk>)** → [pytorch/torch/distributed/fsdp/_fully_shard/_fully_shard.py:L70-L96](../../OSS/pytorch/torch/distributed/fsdp/_fully_shard/_fully_shard.py#L70-L96) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/fsdp/_fully_shard/_fully_shard.py#L70-L96).
  `fully_shard` transforms module parameters into sharded state with hooks around forward and backward; trace how parameter materialization and resharding bracket computation.
- **[Module 47 — Tensor, Pipeline, Context, and Expert Parallelism](<../originals/pytorch-systems-and-deployment-curriculum/modules/47-tensor-pipeline-context-and-expert-parallelism.md#local-source-walk>)** → [pytorch/torch/distributed/pipelining/stage.py:L146-L172](../../OSS/pytorch/torch/distributed/pipelining/stage.py#L146-L172) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/pipelining/stage.py#L146-L172).
  A pipeline stage owns input/output shapes, buffers, and execution state for a scheduled model partition. Trace how stage boundaries constrain tensor shapes and communication.
- **[Module 48 — Distributed Checkpointing, Elasticity, and Reliability](<../originals/pytorch-systems-and-deployment-curriculum/modules/48-distributed-checkpointing-elasticity-and-reliability.md#local-source-walk>)** → [pytorch/torch/distributed/checkpoint/state_dict_saver.py:L85-L111](../../OSS/pytorch/torch/distributed/checkpoint/state_dict_saver.py#L85-L111) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/checkpoint/state_dict_saver.py#L85-L111).
  Distributed checkpoint saving maps logical state to storage plans and writes across ranks; follow the planner, storage writer, and completion path.
- **[Module 16 — Serialization, Checkpoints, and Model Artifacts](<../originals/pytorch-systems-and-deployment-curriculum/modules/16-serialization-checkpoints-and-model-artifacts.md#local-source-walk>)** → [pytorch/torch/serialization.py:L941-L967](../../OSS/pytorch/torch/serialization.py#L941-L967) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/serialization.py#L941-L967).
  Serialization distinguishes tensor storage, metadata, and object reconstruction. Read the save path beside the matching load path and note the trust boundary for pickle-based objects.
- **[Module 49 — NCCL, Topology, Profiling, and Communication Performance](<../originals/pytorch-systems-and-deployment-curriculum/modules/49-nccl-topology-profiling-and-communication-performance.md#local-source-walk>)** → [pytorch/torch/csrc/distributed/c10d/NCCLUtils.hpp:L237-L263](../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLUtils.hpp#L237-L263) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/distributed/c10d/NCCLUtils.hpp#L237-L263).
  This C++ wrapper manages NCCL communicator lifecycle and error state. Relate communicator ownership and stream use to the topology and profiling material.
- **[Module 50 — Training–Serving Parallelism Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md#local-source-walk>)** → [pytorch/torch/export/exported_program.py:L1100-L1126](../../OSS/pytorch/torch/export/exported_program.py#L1100-L1126) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/exported_program.py#L1100-L1126).
  The exported program is the interchange point between training code and downstream serving runtimes. Inspect its graph signature, state/constants, and validation before deployment.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.
- [Component 096: torch/csrc/distributed / direct files, autograd, c10d, fsdp](../oss-repo-guides/pytorch/components/096-torch-csrc-distributed-direct-files-autograd-c10d-fsdp.md) — explains the 1 source file linked from this page as part of its full component ledger of 260 tracked files.
- [Component 101: torch/distributed / direct files, _backends, _composable, _hooks, more](../oss-repo-guides/pytorch/components/101-torch-distributed-direct-files-backends-composable-hooks-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 298 tracked files.
- [Component 102: torch/distributed / optim, pipelining, rpc, tensor](../oss-repo-guides/pytorch/components/102-torch-distributed-optim-pipelining-rpc-tensor.md) — explains the 1 source file linked from this page as part of its full component ledger of 103 tracked files.
