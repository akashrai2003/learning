# Requirements

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 36

## Component responsibility

This guide groups the tracked files owned by `requirements` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`requirements/build/cpu.txt#L1`](../../../../OSS/vllm/requirements/build/cpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/build/cuda.txt#L1`](../../../../OSS/vllm/requirements/build/cuda.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/build/hybrid-test-deps.in#L1`](../../../../OSS/vllm/requirements/build/hybrid-test-deps.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/build/hybrid-test-deps.txt#L1`](../../../../OSS/vllm/requirements/build/hybrid-test-deps.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/build/rust.txt#L1`](../../../../OSS/vllm/requirements/build/rust.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/build/tpu.txt#L1`](../../../../OSS/vllm/requirements/build/tpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/common.txt#L1`](../../../../OSS/vllm/requirements/common.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/cpu.txt#L1`](../../../../OSS/vllm/requirements/cpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/cuda.txt#L1`](../../../../OSS/vllm/requirements/cuda.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/dev.txt#L1`](../../../../OSS/vllm/requirements/dev.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/docs.in#L1`](../../../../OSS/vllm/requirements/docs.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/docs.txt#L1`](../../../../OSS/vllm/requirements/docs.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/kv_connectors.txt#L1`](../../../../OSS/vllm/requirements/kv_connectors.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/kv_connectors_cu12.txt#L1`](../../../../OSS/vllm/requirements/kv_connectors_cu12.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/lint.txt#L1`](../../../../OSS/vllm/requirements/lint.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/rocm.txt#L1`](../../../../OSS/vllm/requirements/rocm.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/rubin-prerelease.txt#L1`](../../../../OSS/vllm/requirements/rubin-prerelease.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/cpu.txt#L1`](../../../../OSS/vllm/requirements/test/cpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/cuda.in#L1`](../../../../OSS/vllm/requirements/test/cuda.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/cuda.txt#L1`](../../../../OSS/vllm/requirements/test/cuda.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/kv_connectors_cuda.in#L1`](../../../../OSS/vllm/requirements/test/kv_connectors_cuda.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/kv_connectors_cuda.overrides#L1`](../../../../OSS/vllm/requirements/test/kv_connectors_cuda.overrides#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/kv_connectors_cuda.txt#L1`](../../../../OSS/vllm/requirements/test/kv_connectors_cuda.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/kv_connectors_xpu.in#L1`](../../../../OSS/vllm/requirements/test/kv_connectors_xpu.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/kv_connectors_xpu.overrides#L1`](../../../../OSS/vllm/requirements/test/kv_connectors_xpu.overrides#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/kv_connectors_xpu.txt#L1`](../../../../OSS/vllm/requirements/test/kv_connectors_xpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/nightly-torch.txt#L1`](../../../../OSS/vllm/requirements/test/nightly-torch.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/quantization_deps.in#L1`](../../../../OSS/vllm/requirements/test/quantization_deps.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/quantization_deps_cuda.txt#L1`](../../../../OSS/vllm/requirements/test/quantization_deps_cuda.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/quantization_deps_rocm.txt#L1`](../../../../OSS/vllm/requirements/test/quantization_deps_rocm.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/rocm.in#L1`](../../../../OSS/vllm/requirements/test/rocm.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/rocm.txt#L1`](../../../../OSS/vllm/requirements/test/rocm.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/xpu.in#L1`](../../../../OSS/vllm/requirements/test/xpu.in#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/test/xpu.txt#L1`](../../../../OSS/vllm/requirements/test/xpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/tpu.txt#L1`](../../../../OSS/vllm/requirements/tpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`requirements/xpu.txt#L1`](../../../../OSS/vllm/requirements/xpu.txt#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |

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

**Coverage ledger:** 36 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
