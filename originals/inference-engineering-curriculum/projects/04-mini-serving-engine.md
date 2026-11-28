# Capstone 04 — Mini Paged and Continuously Batched Serving Engine

## Objective

Build a small engine that makes request scheduling and KV-cache ownership
explicit. It need not beat vLLM or SGLang. It must be correct, observable, and
useful for controlled experiments.

## Required behavior

- asynchronous request arrival;
- tokenization outside or explicitly inside measured latency;
- prefill and one-token decode phases;
- block-based KV allocation and logical-to-physical mapping;
- continuous batching;
- configurable token budget and sequence limit;
- cancellation and completion cleanup;
- chunked prefill;
- prefix-cache lookup/reuse;
- streaming output events;
- per-request and aggregate metrics.

Optional after correctness:

- speculative decoding;
- priority/deadline policy;
- swapping/preemption;
- multimodal encoder scheduling;
- disaggregated prefill/decode simulation.

## Architecture

Keep boundaries visible:

```text
frontend/admission
 → request state
 → scheduler
 → cache/block manager
 → batch/model runner
 → sampler
 → output processor
```

The model runner may initially use the reference decoder. Later, substitute a
small Hugging Face model or optimized operator without changing scheduler
invariants.

## Cache invariants

Test:

- no physical block has conflicting owners;
- reference counts match shared prefixes;
- freed blocks return exactly once;
- sequence logical positions map to correct tokens;
- partial/tail blocks preserve valid-token counts;
- cancellation and exceptions release all owned blocks;
- copy-on-write or sharing semantics are explicit;
- cached decode matches the non-paged reference.

Use randomized event sequences and an invariant checker.

## Scheduler experiments

Compare:

1. static batching;
2. decode-priority continuous batching;
3. token-budget scheduling;
4. chunked prefill;
5. prefix-aware scheduling/reuse.

For controlled synthetic arrivals, measure:

- TTFT, ITL/TPOT, E2E distributions;
- input/output/request throughput;
- goodput under declared SLOs;
- queue time by phase;
- cache utilization and internal fragmentation;
- prefix hit rate and saved prefill tokens;
- starvation/fairness;
- batch composition over time.

Plot the load curve through saturation.

## Event-driven simulator first

Before coupling to real GPU execution, implement a deterministic simulator whose
prefill/decode service times are functions of token counts and batch size. This
lets you test scheduling policies without noisy kernels.

Then calibrate the service-time model from local GPU measurements and finally
connect the actual model runner. Compare predicted versus measured behavior and
explain the residual.

## Prefix-cache requirements

Define:

- token/block hash input;
- model, adapter, position, modality, and cache-format identity;
- collision handling;
- eviction policy;
- partial-block treatment;
- invalidation;
- accounting for hit/miss/eviction.

String-prefix equality is insufficient if tokenization or model state differs.

## Speculative extension

If added, verify that accepted-token output exactly follows the target
distribution for the chosen algorithm. Record:

- draft cost;
- verification cost;
- mean accepted tokens;
- rollback/cache cost;
- end-to-end latency and throughput.

Do not report acceptance rate alone.

## Acceptance gate

Given a recorded sequence of arrivals, allocations, prefix hits, cancellations,
and completions, reproduce scheduler/cache state step by step. Demonstrate that
all invariants hold, then show a workload where chunked prefill improves decode
tail latency while changing TTFT or throughput in a predictable direction.

## Stretch work

- Rust or C++ control plane;
- multi-process model runner;
- CUDA graph batch-size table;
- LoRA-aware cache identity;
- multimodal processor cache;
- context-parallel cache mapping;
- prefill/decode disaggregation with transfer cost.

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [vllm/vllm/v1/core/sched/scheduler.py:L99-L125](../../../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L99-L125) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/sched/scheduler.py#L99-L125).
  **What to learn here:** This scheduler is a concrete model for a minimal request queue, token budget, KV allocation, and per-step batch plan.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [vLLM](../../../oss-repo-guides/vllm/README.md)
- [Vllm / V1 / Core](../../../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
