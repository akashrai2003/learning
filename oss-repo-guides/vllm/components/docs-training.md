# Docs / Training

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 19

## Component responsibility

This guide groups the tracked files owned by `docs/training` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/training/README.md#L1`](../../../../OSS/vllm/docs/training/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/async_rl.md#L1`](../../../../OSS/vllm/docs/training/async_rl.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/rollout_artifacts/README.md#L1`](../../../../OSS/vllm/docs/training/rollout_artifacts/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/rollout_artifacts/prompt_token_id_logprobs.md#L1`](../../../../OSS/vllm/docs/training/rollout_artifacts/prompt_token_id_logprobs.md#L1) | # scores[i, j] = log p(student_topk_ids[i][j] \| prompt_ids + response_ids[:i]) |
| [`docs/training/rollout_artifacts/routed_experts.md#L1`](../../../../OSS/vllm/docs/training/rollout_artifacts/routed_experts.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/rollout_artifacts/sampling_mask.md#L1`](../../../../OSS/vllm/docs/training/rollout_artifacts/sampling_mask.md#L1) | #   mask.token_ids[i] = token IDs in the sampling support for generated token i |
| [`docs/training/trl.md#L1`](../../../../OSS/vllm/docs/training/trl.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/README.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/README.md#L1) | engine = WeightTransferTrainerFactory.trainer_init( |
| [`docs/training/weight_updates/direct_reload.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/direct_reload.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/engines/base.md#L45`](../../../../OSS/vllm/docs/training/weight_updates/engines/base.md#L45) | WeightTransferTrainerFactory.register_engine( **Symbols:** `ParamMeta` (L45), `PipelineStageSource` (L108), `__init__` (L113), `metadata` (L119), `iter_full` (L125), `VLLMWeightSyncClient` (L147), `init_weight_transfer_engine` (L148), `start_weight_update` (L149). |
| [`docs/training/weight_updates/engines/connex.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/connex.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/engines/ipc.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/ipc.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/engines/m2n.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/m2n.md#L1) | engine = WeightTransferTrainerFactory.trainer_init( |
| [`docs/training/weight_updates/engines/modelexpress.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/modelexpress.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/engines/nccl.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/nccl.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/engines/sharded_rdt.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/sharded_rdt.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/engines/sparse_disk.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/engines/sparse_disk.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/training/weight_updates/layerwise.md#L31`](../../../../OSS/vllm/docs/training/weight_updates/layerwise.md#L31) | mul_path = "inference-optimization/Qwen3-0.6B-debug-multiply" **Symbols:** `Fp8PerTensorOnlineLinearMethod` (L31), `create_weights` (L37), `process_weights_after_loading` (L47). |
| [`docs/training/weight_updates/weight_checker.md#L1`](../../../../OSS/vllm/docs/training/weight_updates/weight_checker.md#L1) | curl -X POST "$URL/pause?mode=abort" |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 19 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
