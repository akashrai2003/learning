# Vllm / Models / Qwen3 5

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 23

## Component responsibility

This guide groups the tracked files owned by `vllm/models/qwen3_5` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/qwen3_5/__init__.py#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/__init__.py#L1) | Qwen3.5 model — hardware-isolated entry point. |
| [`vllm/models/qwen3_5/amd/__init__.py#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/amd/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/qwen3_5/amd/model.py#L137`](../../../../OSS/vllm/vllm/models/qwen3_5/amd/model.py#L137) | Inference-only Qwen3.5 Series, AMD ROCm implementation. **Symbols:** `_fused_gdn_gated_rms_norm` (L137), `Qwen3_5RMSNorm` (L144), `__init__` (L156), `forward` (L165), `forward_reduced` (L174), `Qwen3_5DecoderLayer` (L187), `__init__` (L188), `forward` (L320). |
| [`vllm/models/qwen3_5/amd/mtp.py#L53`](../../../../OSS/vllm/vllm/models/qwen3_5/amd/mtp.py#L53) | Inference-only Qwen3_5 MTP model. **Symbols:** `Qwen3_5MultiTokenPredictor` (L53), `__init__` (L56), `embed_input_ids` (L130), `forward` (L133), `load_weights` (L191), `Qwen3_5MTP` (L203), `__init__` (L213), `embed_input_ids` (L242). |
| [`vllm/models/qwen3_5/common/__init__.py#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/common/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/qwen3_5/common/fused_gdn_gated_norm.py#L12`](../../../../OSS/vllm/vllm/models/qwen3_5/common/fused_gdn_gated_norm.py#L12) | FLA-equivalent per-head gated RMS norm with token-strided z. **Symbols:** `_fused_gdn_gated_rms_norm_kernel` (L12), `fused_gdn_gated_rms_norm` (L75). |
| [`vllm/models/qwen3_5/nvidia/__init__.py#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/nvidia/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/qwen3_5/nvidia/model.py#L145`](../../../../OSS/vllm/vllm/models/qwen3_5/nvidia/model.py#L145) | Inference-only Qwen3.5 Series compatible with HuggingFace weights. **Symbols:** `_norm_quant_key` (L145), `_fused_gdn_gated_rms_norm_quant` (L165), `Qwen3_5RMSNorm` (L188), `__init__` (L202), `forward` (L214), `forward_fused` (L231), `Qwen3_5DecoderLayer` (L289), `__init__` (L290). |
| [`vllm/models/qwen3_5/nvidia/mtp.py#L46`](../../../../OSS/vllm/vllm/models/qwen3_5/nvidia/mtp.py#L46) | Inference-only Qwen3_5 MTP model. **Symbols:** `Qwen3_5MultiTokenPredictor` (L46), `__init__` (L49), `embed_input_ids` (L107), `forward` (L110), `load_weights` (L157), `Qwen3_5MTP` (L162), `__init__` (L172), `embed_input_ids` (L198). |
| [`vllm/models/qwen3_5/nvidia/ops/__init__.py#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/nvidia/ops/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/qwen3_5/nvidia/ops/fused_allreduce_norm_quant.py#L48`](../../../../OSS/vllm/vllm/models/qwen3_5/nvidia/ops/fused_allreduce_norm_quant.py#L48) | TP all-reduce + residual add + Gemma RMSNorm + consumer input quant. **Symbols:** `_get_workspace` (L48), `fused_allreduce_gemma_rms_norm_quant` (L99). |
| [`vllm/models/qwen3_5/nvidia/ops/fused_norm_quant.py#L41`](../../../../OSS/vllm/vllm/models/qwen3_5/nvidia/ops/fused_norm_quant.py#L41) | Gemma (1 + w) add-RMSNorm fused with the consumer linear's input quant. **Symbols:** `_rcp_approx_ftz` (L41), `_cvt_e2m1x2` (L54), `_gemma_add_rms_norm_quant_kernel` (L76), `gemma_add_rms_norm_quant` (L172), `gemma_add_rms_norm` (L258). |
| [`vllm/models/qwen3_5/xpu/__init__.py#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/qwen3_5/xpu/model.py#L120`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/model.py#L120) | XPU Qwen3.5 implementation adapted from the NVIDIA eager model. **Symbols:** `Qwen3_5SparseMoeBlock` (L120), `_xpu_moe_shared_fused_plan` (L124), `forward` (L127), `Qwen3_5DecoderLayer` (L140), `__init__` (L141), `Qwen3_5Model` (L235), `__init__` (L247), `get_layer` (L268). |
| [`vllm/models/qwen3_5/xpu/mtp.py#L45`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/mtp.py#L45) | Inference-only Qwen3_5 MTP model. **Symbols:** `Qwen3_5MultiTokenPredictor` (L45), `__init__` (L48), `embed_input_ids` (L117), `forward` (L120), `load_weights` (L171), `Qwen3_5MTP` (L176), `process_weights_after_loading` (L177), `__init__` (L189). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/README.md#L1`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`vllm/models/qwen3_5/xpu/specialized_decode/__init__.py#L13`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/__init__.py#L13) | Opt-in small-row MoE fusion over the Qwen3.5 XPU eager backbone. **Symbols:** `is_requested` (L13). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/config.py#L15`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/config.py#L15) | Deployment qualification for the opt-in XPU MoE executor. **Symbols:** `agree` (L15), `validate_deployment` (L33). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/hooks.py#L13`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/hooks.py#L13) | Build optional MoE executors before memory profiling and graph capture. **Symbols:** `initialize_specialized_decode` (L13). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/model_state.py#L8`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/model_state.py#L8) | Qwen3.5 XPU batch semantics over the standard hybrid ModelState. **Symbols:** `Qwen3_5XPUModelState` (L8), `__init__` (L11), `prepare_inputs` (L16), `prepare_dummy_inputs` (L21). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/moe.py#L22`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/moe.py#L22) | Bind and execute routed + gated shared experts for eligible decode rows. **Symbols:** `FusedMoeDecode` (L22), `__init__` (L25), `_binding` (L93), `bindings_match` (L103), `scratch_bytes` (L124), `get_plan` (L127), `run` (L146). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/planning.py#L18`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/planning.py#L18) | Host-only batch planning and bounded observability for MoE specialization. **Symbols:** `DecodeStep` (L18), `DecodeRuntime` (L25), `__init__` (L28), `prepare_step` (L34), `prepare_capture` (L59), `snapshot` (L65). |
| [`vllm/models/qwen3_5/xpu/specialized_decode/weights.py#L23`](../../../../OSS/vllm/vllm/models/qwen3_5/xpu/specialized_decode/weights.py#L23) | Qualify and prepare the model parameters read by specialized MoE decode. **Symbols:** `get_weights` (L23), `prepare_weights` (L157). |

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

**Coverage ledger:** 23 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
