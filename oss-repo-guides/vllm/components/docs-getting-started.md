# Docs / Getting Started

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 15

## Component responsibility

This guide groups the tracked files owned by `docs/getting_started` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/getting_started/installation/.nav.yml#L1`](../../../../OSS/vllm/docs/getting_started/installation/.nav.yml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`docs/getting_started/installation/README.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/getting_started/installation/cpu.apple.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/cpu.apple.inc.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/getting_started/installation/cpu.arm.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/cpu.arm.inc.md#L1) | docker build -f docker/Dockerfile.cpu \ |
| [`docs/getting_started/installation/cpu.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/cpu.md#L1) | # Actually, `seccomp=unconfined` bypasses the seccomp for container, |
| [`docs/getting_started/installation/cpu.s390x.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/cpu.s390x.inc.md#L1) | docker run --rm \ |
| [`docs/getting_started/installation/cpu.x86.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/cpu.x86.inc.md#L1) | uv pip install "https://github.com/vllm-project/vllm/releases/download/v${VLLM_VERSION}/vllm-${VLLM_VERSION}+cpu-cp38-abi3-manylinux_2_34_x86_64.whl" --torch-backend cpu |
| [`docs/getting_started/installation/device.template.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/device.template.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/getting_started/installation/gpu.apple.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/gpu.apple.inc.md#L1) | source ~/.venv-vllm-metal/bin/activate |
| [`docs/getting_started/installation/gpu.cuda.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/gpu.cuda.inc.md#L1) | export VLLM_VERSION=$(curl -s https://pypi.org/pypi/vllm/json \| jq -r .info.version) |
| [`docs/getting_started/installation/gpu.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/gpu.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/getting_started/installation/gpu.rocm.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/gpu.rocm.inc.md#L1) | uv pip install vllm==${VLLM_VERSION} --extra-index-url https://wheels.vllm.ai/rocm/${VLLM_VERSION}/${VLLM_ROCM_VARIANT} |
| [`docs/getting_started/installation/gpu.xpu.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/gpu.xpu.inc.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/getting_started/installation/python_env_setup.inc.md#L1`](../../../../OSS/vllm/docs/getting_started/installation/python_env_setup.inc.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/getting_started/quickstart.md#L1`](../../../../OSS/vllm/docs/getting_started/quickstart.md#L1) | vllm serve Qwen/Qwen2.5-1.5B-Instruct --attention-backend FLASH_ATTN |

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

**Coverage ledger:** 15 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
