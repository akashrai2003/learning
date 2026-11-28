# Vllm / Model Executor / Layers / Fused Moe / Runner

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/fused_moe/runner` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/fused_moe/runner/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/runner/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/fused_moe/runner/moe_runner.py#L71`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/runner/moe_runner.py#L71) | Standard MoE runner implementation for executing Mixture of Experts layers. **Symbols:** `register_layer_for_moe_forward_op` (L71), `get_layer_from_name` (L84), `_resolve_layer_name` (L114), `_moe_forward` (L129), `_moe_forward_fake` (L149), `_moe_forward_shared` (L166), `_moe_forward_shared_fake` (L186), `_unpack` (L229). |
| [`vllm/model_executor/layers/fused_moe/runner/moe_runner_interface.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/runner/moe_runner_interface.py#L19) | Abstract base class for Mixture of Experts (MoE) runners. **Symbols:** `MoERunnerInterface` (L19), `__init__` (L27), `forward` (L33), `shared_experts` (L44), `_quant_method` (L49), `_replace_quant_method` (L54), `layer_id` (L65), `is_monolithic` (L74). |
| [`vllm/model_executor/layers/fused_moe/runner/shared_experts.py#L26`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/runner/shared_experts.py#L26) | Python implementation module: SharedExpertsOrder, SharedExperts, __init__, _set_moe_config, _disable_shared_experts_overlap, _determine_shared_experts_order. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `SharedExpertsOrder` (L26), `SharedExperts` (L40), `__init__` (L41), `_set_moe_config` (L86), `_disable_shared_experts_overlap` (L90), `_determine_shared_experts_order` (L120), `maybe_forward_async` (L142), `wait` (L163). |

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

**Coverage ledger:** 4 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
