# Project 04 — Distributed Systems Dossier

**Window:** Weeks 26–31 · **Prerequisites:** Modules 43–50

Create a small multi-process laboratory that makes placement, collectives, and
failure behavior concrete. One GPU is enough to learn the contracts using CPU
process groups or local multi-process simulation; use multiple GPUs or a remote
cluster only when legitimately available.

## Required scope

- A two-rank collective exercise with explicit rank/world-size/group setup and
  a deadlock/error case explained.
- A DDP run that measures scaling, synchronization points, unused/conditional
  parameter behavior, and data-sharding correctness.
- An FSDP or sharding experiment with a memory-accounting table: parameters,
  gradients, optimizer state, activations, communication buffers, and
  checkpoint form.
- A DeviceMesh/DTensor placement sketch, including an explanation of `Shard`,
  `Replicate`, and `Partial` for your chosen operation.
- A distributed checkpoint/recovery drill and a topology/NCCL trace where
  hardware permits.
- A design translation from training partitioning to LLM serving tensor/pipeline
  /expert parallelism. Mark what does **not** transfer because traffic and cache
  behavior differ.

## Deliverables and gate

Produce a rank-by-rank timeline, placement diagram, memory ledger, benchmark
manifest, and a recovery postmortem. You pass when you can diagnose a hang or
wrong result through group membership, rank order, mesh consistency, device
selection, data partitioning, or collective mismatch rather than changing flags
at random.

**Inference bridge:** Inference 45–47, especially the distinction between
training all-reduce/shard traffic and serving prefill/decode/cache traffic.

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [pytorch/torch/nn/parallel/distributed.py:L461-L487](../../../../OSS/pytorch/torch/nn/parallel/distributed.py#L461-L487) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/parallel/distributed.py#L461-L487).
  **What to learn here:** Use DDP’s reducer and bucket boundaries to frame the collective trace and failure evidence.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [PyTorch](../../../oss-repo-guides/pytorch/README.md)
- [Component 085: torch / masked, monitor, mps, mtia, more](../../../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
