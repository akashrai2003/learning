# Docs / Models

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 17

## Component responsibility

This guide groups the tracked files owned by `docs/models` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/models/extensions/fastsafetensor.md#L1`](../../../../OSS/vllm/docs/models/extensions/fastsafetensor.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/extensions/instanttensor.md#L1`](../../../../OSS/vllm/docs/models/extensions/instanttensor.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/extensions/runai_model_streamer.md#L1`](../../../../OSS/vllm/docs/models/extensions/runai_model_streamer.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/extensions/tensorizer.md#L1`](../../../../OSS/vllm/docs/models/extensions/tensorizer.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/generative_models.md#L1`](../../../../OSS/vllm/docs/models/generative_models.md#L1) | custom_template = load_chat_template(chat_template="<path_to_template>") |
| [`docs/models/hardware_supported_models/cpu.md#L1`](../../../../OSS/vllm/docs/models/hardware_supported_models/cpu.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/hardware_supported_models/xpu.md#L1`](../../../../OSS/vllm/docs/models/hardware_supported_models/xpu.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/pooling_models/README.md#L323`](../../../../OSS/vllm/docs/models/pooling_models/README.md#L323) | # vllm serve intfloat/e5-small **Symbols:** `inspect` (L323). |
| [`docs/models/pooling_models/classify.md#L1`](../../../../OSS/vllm/docs/models/pooling_models/classify.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/pooling_models/embed.md#L248`](../../../../OSS/vllm/docs/models/pooling_models/embed.md#L248) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `create_chat_embeddings` (L248). |
| [`docs/models/pooling_models/reward.md#L1`](../../../../OSS/vllm/docs/models/pooling_models/reward.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/pooling_models/scoring.md#L1`](../../../../OSS/vllm/docs/models/pooling_models/scoring.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/pooling_models/specific_models.md#L1`](../../../../OSS/vllm/docs/models/pooling_models/specific_models.md#L1) | vllm serve lightonai/GTE-ModernColBERT-v1 \ |
| [`docs/models/pooling_models/token_classify.md#L1`](../../../../OSS/vllm/docs/models/pooling_models/token_classify.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/pooling_models/token_embed.md#L1`](../../../../OSS/vllm/docs/models/pooling_models/token_embed.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/structured_decisions_models.md#L1`](../../../../OSS/vllm/docs/models/structured_decisions_models.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/models/supported_models.md#L110`](../../../../OSS/vllm/docs/models/supported_models.md#L110) | class MyExperts(nn.ModuleList): **Symbols:** `MyAttention` (L110), `__init__` (L113), `forward` (L120), `MyExperts` (L136), `forward` (L137), `MySparseMoEBlock` (L141), `__init__` (L142), `forward` (L147). |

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

**Coverage ledger:** 17 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
