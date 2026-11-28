# Week 26: Distributed fundamentals on available hardware

Days 176–182 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Two-process collective lab and inference communication model.

**Prerequisite:** Pass the relevant gates from [week 25](week-25.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-176"></a>

## Day 176 — Collectives

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P43 — Module 43 — Process Groups, Collectives, and `torch.distributed`](../originals/pytorch-systems-and-deployment-curriculum/modules/43-process-groups-collectives-and-torch-distributed.md); [I45 — Module 45 — Distributed Inference Parallelism](../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md). Focus on collectives, using the task below to select the relevant subsection.

**External entry:** [torch.distributed](https://docs.pytorch.org/docs/stable/distributed.html). See [resource verification notes](../RESOURCES.md).

**Do:** Draw all-reduce, all-gather and reduce-scatter on small arrays.

**Done when:** Compute expected outputs by hand before running code.

**Career block:** Recall one coding or debugging pattern relevant to distributed semantics; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-176.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-177"></a>

## Day 177 — Two-process lab

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P43 — Module 43 — Process Groups, Collectives, and `torch.distributed`](../originals/pytorch-systems-and-deployment-curriculum/modules/43-process-groups-collectives-and-torch-distributed.md). Focus on two-process lab, using the task below to select the relevant subsection.

**External entry:** [torch.distributed](https://docs.pytorch.org/docs/stable/distributed.html). See [resource verification notes](../RESOURCES.md).

**Do:** Run a tiny CPU/Gloo collective example if supported; use explicit rank/world-size setup and timeouts.

**Done when:** Each rank gets the expected result and exits cleanly.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to distributed semantics. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-177.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-178"></a>

## Day 178 — Serving parallelism

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I45 — Module 45 — Distributed Inference Parallelism](../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md); [P50 — Module 50 — Training–Serving Parallelism Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md). Focus on serving parallelism, using the task below to select the relevant subsection.

**External entry:** [Megatron-LM paper](https://arxiv.org/abs/1909.08053). See [resource verification notes](../RESOURCES.md).

**Do:** Map tensor and pipeline parallelism onto the reference decoder's tensors and cache.

**Done when:** State which activations move and which weights/cache remain local.

**Career block:** Add one verified distributed semantics observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-178.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-179"></a>

## Day 179 — Placement model

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P46 — Module 46 — DeviceMesh and DTensor](../originals/pytorch-systems-and-deployment-curriculum/modules/46-devicemesh-and-dtensor.md). Focus on placement model, using the task below to select the relevant subsection.

**External entry:** [DeviceMesh API](https://docs.pytorch.org/docs/stable/distributed.tensor.html). See [resource verification notes](../RESOURCES.md).

**Do:** Work through a small DeviceMesh/DTensor placement example using supported hardware or a labeled simulation.

**Done when:** Explain shard versus replicate and the required redistribution.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-179.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-180"></a>

## Day 180 — Communication cost

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P49 — Module 49 — NCCL, Topology, Profiling, and Communication Performance](../originals/pytorch-systems-and-deployment-curriculum/modules/49-nccl-topology-profiling-and-communication-performance.md); [I45 — Module 45 — Distributed Inference Parallelism](../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md). Focus on communication cost, using the task below to select the relevant subsection.

**External entry:** [NCCL user guide](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/). See [resource verification notes](../RESOURCES.md).

**Do:** Estimate bytes and latency terms for one collective and compare only with measurements you can actually make.

**Done when:** Do not infer multi-GPU scaling from CPU processes or one GPU.

**Career block:** Explain distributed semantics aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-180.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-181"></a>

## Day 181 — Distributed gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P43 — Module 43 — Process Groups, Collectives, and `torch.distributed`](../originals/pytorch-systems-and-deployment-curriculum/modules/43-process-groups-collectives-and-torch-distributed.md); [P50 — Module 50 — Training–Serving Parallelism Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md). Focus on distributed gate, using the task below to select the relevant subsection.

**External entry:** [torch.distributed](https://docs.pytorch.org/docs/stable/distributed.html). See [resource verification notes](../RESOURCES.md).

**Do:** Write a training-versus-serving parallelism comparison with one failure scenario.

**Done when:** The report names topology, backend and the limits of the local experiment.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use distributed semantics as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-181.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Distinguish semantic experiments from multi-GPU performance evidence. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-182"></a>

## Day 182 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Distinguish semantic experiments from multi-GPU performance evidence.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 43 — Process Groups, Collectives, and `torch.distributed`](<../originals/pytorch-systems-and-deployment-curriculum/modules/43-process-groups-collectives-and-torch-distributed.md#local-source-walk>)** → [pytorch/torch/distributed/distributed_c10d.py:L2268-L2294](../../OSS/pytorch/torch/distributed/distributed_c10d.py#L2268-L2294) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/distributed_c10d.py#L2268-L2294).
  Process-group initialization fixes the world, rank, backend, and rendezvous contract used by collectives; trace how those choices flow to a concrete collective call.
- **[Module 45 — Distributed Inference Parallelism](<../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md#local-source-walk>)** → [vllm/vllm/distributed/parallel_state.py:L423-L449](../../OSS/vllm/vllm/distributed/parallel_state.py#L423-L449) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/distributed/parallel_state.py#L423-L449).
  The coordinator records rank groups and communication topology. Trace group construction to the collective or worker placement that consumes it.
- **[Module 50 — Training–Serving Parallelism Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md#local-source-walk>)** → [pytorch/torch/export/exported_program.py:L1100-L1126](../../OSS/pytorch/torch/export/exported_program.py#L1100-L1126) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/exported_program.py#L1100-L1126).
  The exported program is the interchange point between training code and downstream serving runtimes. Inspect its graph signature, state/constants, and validation before deployment.
- **[Module 46 — DeviceMesh and DTensor](<../originals/pytorch-systems-and-deployment-curriculum/modules/46-devicemesh-and-dtensor.md#local-source-walk>)** → [pytorch/torch/distributed/tensor/_api.py:L352-L378](../../OSS/pytorch/torch/distributed/tensor/_api.py#L352-L378) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/distributed/tensor/_api.py#L352-L378).
  DTensor pairs a local tensor with global shape and placement metadata. Follow redistribution and dispatch to see where communication is implied by a tensor operation.
- **[Module 49 — NCCL, Topology, Profiling, and Communication Performance](<../originals/pytorch-systems-and-deployment-curriculum/modules/49-nccl-topology-profiling-and-communication-performance.md#local-source-walk>)** → [pytorch/torch/csrc/distributed/c10d/NCCLUtils.hpp:L237-L263](../../OSS/pytorch/torch/csrc/distributed/c10d/NCCLUtils.hpp#L237-L263) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/distributed/c10d/NCCLUtils.hpp#L237-L263).
  This C++ wrapper manages NCCL communicator lifecycle and error state. Relate communicator ownership and stream use to the topology and profiling material.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [Strata](../oss-repo-guides/Strata/README.md)
- [Engine tensor parallel](../oss-repo-guides/Strata/components/engine-tensor-parallel.md) — explains the 1 source file linked from this page as part of its full component ledger of 3 tracked files.

### [Basalt](../oss-repo-guides/basalt/README.md)
- [Src / Model](../oss-repo-guides/basalt/components/src-model.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 096: torch/csrc/distributed / direct files, autograd, c10d, fsdp](../oss-repo-guides/pytorch/components/096-torch-csrc-distributed-direct-files-autograd-c10d-fsdp.md) — explains the 1 source file linked from this page as part of its full component ledger of 260 tracked files.
- [Component 101: torch/distributed / direct files, _backends, _composable, _hooks, more](../oss-repo-guides/pytorch/components/101-torch-distributed-direct-files-backends-composable-hooks-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 298 tracked files.
- [Component 102: torch/distributed / optim, pipelining, rpc, tensor](../oss-repo-guides/pytorch/components/102-torch-distributed-optim-pipelining-rpc-tensor.md) — explains the 1 source file linked from this page as part of its full component ledger of 103 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Distributed](../oss-repo-guides/vllm/components/vllm-distributed.md) — explains the 1 source file linked from this page as part of its full component ledger of 242 tracked files.
