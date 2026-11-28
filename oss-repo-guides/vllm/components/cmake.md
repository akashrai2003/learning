# Cmake

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 13

## Component responsibility

This guide groups the tracked files owned by `cmake` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`cmake/cpu_extension.cmake#L1`](../../../../OSS/vllm/cmake/cpu_extension.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/deepgemm.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/deepgemm.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/deepselect.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/deepselect.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/flashkda.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/flashkda.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/flashmla.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/flashmla.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/fmha_sm100.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/fmha_sm100.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/tml_fa4.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/tml_fa4.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/triton_kernels.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/triton_kernels.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/external_projects/vllm_flash_attn.cmake#L1`](../../../../OSS/vllm/cmake/external_projects/vllm_flash_attn.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/hipify.py#L22`](../../../../OSS/vllm/cmake/hipify.py#L22) | Match torch.utils.hipify.hipify_python.preprocessor fout_path naming. **Symbols:** `_expected_hip_build_path` (L22). |
| [`cmake/patches/pytorch_stable_string.patch#L1`](../../../../OSS/vllm/cmake/patches/pytorch_stable_string.patch#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/rocm_rdna_attn.cmake#L1`](../../../../OSS/vllm/cmake/rocm_rdna_attn.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`cmake/utils.cmake#L1`](../../../../OSS/vllm/cmake/utils.cmake#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |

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

**Coverage ledger:** 13 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
