# Docker

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 20

## Component responsibility

This guide groups the tracked files owned by `docker` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docker/Dockerfile#L1`](../../../../OSS/vllm/docker/Dockerfile#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.cpu#L1`](../../../../OSS/vllm/docker/Dockerfile.cpu#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.efa#L1`](../../../../OSS/vllm/docker/Dockerfile.efa#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.ppc64le#L1`](../../../../OSS/vllm/docker/Dockerfile.ppc64le#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.rocm#L476`](../../../../OSS/vllm/docker/Dockerfile.rocm#L476) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. **Symbols:** `names` (L476), `load` (L493). |
| [`docker/Dockerfile.rocm_base#L1`](../../../../OSS/vllm/docker/Dockerfile.rocm_base#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.rocm_base_gfx1250#L1`](../../../../OSS/vllm/docker/Dockerfile.rocm_base_gfx1250#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.rocm_gfx1250#L1`](../../../../OSS/vllm/docker/Dockerfile.rocm_gfx1250#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.s390x#L1`](../../../../OSS/vllm/docker/Dockerfile.s390x#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.xpu#L1`](../../../../OSS/vllm/docker/Dockerfile.xpu#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/Dockerfile.zen#L1`](../../../../OSS/vllm/docker/Dockerfile.zen#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/build_vllm_ppc64le.sh#L1`](../../../../OSS/vllm/docker/build_vllm_ppc64le.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/context/base-wheels/.keep`](../../../../OSS/vllm/docker/context/base-wheels/.keep) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/docker-bake-rocm.hcl#L1`](../../../../OSS/vllm/docker/docker-bake-rocm.hcl#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/docker-bake-xpu.hcl#L1`](../../../../OSS/vllm/docker/docker-bake-xpu.hcl#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/docker-bake.hcl#L1`](../../../../OSS/vllm/docker/docker-bake.hcl#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/entrypoints/test_vllm_nonroot_entrypoint.sh#L1`](../../../../OSS/vllm/docker/entrypoints/test_vllm_nonroot_entrypoint.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/entrypoints/vllm-nonroot-entrypoint.sh#L1`](../../../../OSS/vllm/docker/entrypoints/vllm-nonroot-entrypoint.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/keys/ubuntu-toolchain-r.asc#L1`](../../../../OSS/vllm/docker/keys/ubuntu-toolchain-r.asc#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`docker/versions.json#L1`](../../../../OSS/vllm/docker/versions.json#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |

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

**Coverage ledger:** 20 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
