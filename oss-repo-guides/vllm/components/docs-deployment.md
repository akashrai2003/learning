# Docs / Deployment

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 38

## Component responsibility

This guide groups the tracked files owned by `docs/deployment` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/deployment/docker.md#L1`](../../../../OSS/vllm/docs/deployment/docker.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/anyscale.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/anyscale.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/anything-llm.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/anything-llm.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/autogen.md#L36`](../../../../OSS/vllm/docs/deployment/frameworks/autogen.md#L36) | # AutoGen requires Python 3.10 or later. **Symbols:** `main` (L36). |
| [`docs/deployment/frameworks/bentoml.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/bentoml.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/cerebrium.md#L41`](../../../../OSS/vllm/docs/deployment/frameworks/cerebrium.md#L41) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. **Symbols:** `run` (L41). |
| [`docs/deployment/frameworks/chatbox.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/chatbox.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/crusoe.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/crusoe.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/dify.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/dify.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/dstack.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/dstack.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/haystack.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/haystack.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/helm.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/helm.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/hf_inference_endpoints.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/hf_inference_endpoints.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/litellm.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/litellm.md#L1) | # pass the vllm model name |
| [`docs/deployment/frameworks/lobe-chat.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/lobe-chat.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/lws.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/lws.md#L1) | kubectl port-forward svc/vllm-leader 8080:8080 |
| [`docs/deployment/frameworks/modal.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/modal.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/nebius.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/nebius.md#L1) | export VLLM_IMAGE="vllm/vllm-openai@sha256:89c1d0629d377daa3f7f369cbea6167a7b48ea89aaacd12555e2b0b2f7f740d3" |
| [`docs/deployment/frameworks/open-webui.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/open-webui.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/retrieval_augmented_generation.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/retrieval_augmented_generation.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/runpod.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/runpod.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/skypilot.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/skypilot.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/streamlit.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/streamlit.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/frameworks/triton.md#L1`](../../../../OSS/vllm/docs/deployment/frameworks/triton.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/aibrix.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/aibrix.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/dynamo.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/dynamo.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/k8s-aibom.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/k8s-aibom.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/kaito.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/kaito.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/kserve.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/kserve.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/kthena.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/kthena.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/kubeai.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/kubeai.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/kuberay.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/kuberay.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/llamastack.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/llamastack.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/llm-d.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/llm-d.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/llmaz.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/llmaz.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/integrations/production-stack.md#L1`](../../../../OSS/vllm/docs/deployment/integrations/production-stack.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/k8s.md#L1`](../../../../OSS/vllm/docs/deployment/k8s.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/deployment/nginx.md#L1`](../../../../OSS/vllm/docs/deployment/nginx.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |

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

**Coverage ledger:** 38 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
