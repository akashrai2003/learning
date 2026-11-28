# Docs / Contributing

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 20

## Component responsibility

This guide groups the tracked files owned by `docs/contributing` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/contributing/README.md#L1`](../../../../OSS/vllm/docs/contributing/README.md#L1) | uv pip install -r requirements/common.txt -r requirements/dev.txt --torch-backend=auto |
| [`docs/contributing/ci/dependency_hashes.md#L1`](../../../../OSS/vllm/docs/contributing/ci/dependency_hashes.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/ci/failures.md#L1`](../../../../OSS/vllm/docs/contributing/ci/failures.md#L1) | .buildkite/scripts/ci-fetch-log.sh --pr <PR> |
| [`docs/contributing/ci/nightly_builds.md#L1`](../../../../OSS/vllm/docs/contributing/ci/nightly_builds.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/ci/update_pytorch_version.md#L1`](../../../../OSS/vllm/docs/contributing/ci/update_pytorch_version.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/deprecation_policy.md#L1`](../../../../OSS/vllm/docs/contributing/deprecation_policy.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/dockerfile/dockerfile.md#L1`](../../../../OSS/vllm/docs/contributing/dockerfile/dockerfile.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/editing-agent-instructions.md#L1`](../../../../OSS/vllm/docs/contributing/editing-agent-instructions.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/incremental_build.md#L1`](../../../../OSS/vllm/docs/contributing/incremental_build.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/jit_kernel_warmup.md#L23`](../../../../OSS/vllm/docs/contributing/jit_kernel_warmup.md#L23) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `MyKernel` (L23), `CompileKey` (L26), `kernel` (L30), `dispatch` (L33), `get_warmup_keys` (L36), `compile` (L39), `__call__` (L42), `get_warmup_keys` (L64). |
| [`docs/contributing/labels.md#L1`](../../../../OSS/vllm/docs/contributing/labels.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/model/README.md#L1`](../../../../OSS/vllm/docs/contributing/model/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/model/basic.md#L34`](../../../../OSS/vllm/docs/contributing/model/basic.md#L34) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `MyAttention` (L34), `__init__` (L35), `MyDecoderLayer` (L39), `__init__` (L40), `MyModel` (L44), `__init__` (L45), `MyModelForCausalLM` (L51), `__init__` (L52). |
| [`docs/contributing/model/multimodal.md#L15`](../../../../OSS/vllm/docs/contributing/model/multimodal.md#L15) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `YourModelForImage2Seq` (L15), `get_placeholder_str` (L19), `__init__` (L29), `forward` (L51), `_process_image_input` (L96), `embed_multimodal` (L100), `get_supported_mm_limits` (L150), `get_num_image_tokens` (L261). |
| [`docs/contributing/model/registration.md#L29`](../../../../OSS/vllm/docs/contributing/model/registration.md#L29) | def register(): **Symbols:** `register` (L29), `register` (L40). |
| [`docs/contributing/model/tests.md#L1`](../../../../OSS/vllm/docs/contributing/model/tests.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/model/transcription.md#L29`](../../../../OSS/vllm/docs/contributing/model/transcription.md#L29) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `YourASRModel` (L29), `YourASRModel` (L49), `get_speech_to_text_config` (L53), `YourASRModel` (L84), `get_generation_prompt` (L88), `YourASRModel` (L120), `get_generation_prompt` (L124), `validate_language` (L163). |
| [`docs/contributing/profiling.md#L341`](../../../../OSS/vllm/docs/contributing/profiling.md#L341) | $ curl -X POST http://localhost:8000/start_profile **Symbols:** `expensive_function` (L341), `another_function` (L357). |
| [`docs/contributing/release_process.md#L1`](../../../../OSS/vllm/docs/contributing/release_process.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/contributing/vulnerability_management.md#L1`](../../../../OSS/vllm/docs/contributing/vulnerability_management.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |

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
