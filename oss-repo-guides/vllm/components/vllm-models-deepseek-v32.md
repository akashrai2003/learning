# Vllm / Models / Deepseek V32

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 14

## Component responsibility

This guide groups the tracked files owned by `vllm/models/deepseek_v32` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/deepseek_v32/__init__.py#L1`](../../../../OSS/vllm/vllm/models/deepseek_v32/__init__.py#L1) | DeepSeek V3.2 (`deepseek_v32`) platform entry point. |
| [`vllm/models/deepseek_v32/amd/__init__.py#L1`](../../../../OSS/vllm/vllm/models/deepseek_v32/amd/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/deepseek_v32/amd/model.py#L50`](../../../../OSS/vllm/vllm/models/deepseek_v32/amd/model.py#L50) | Python implementation module: DeepseekV32DecoderLayer, __init__, forward, DeepseekV32Model, __init__, embed_input_ids. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `DeepseekV32DecoderLayer` (L50), `__init__` (L51), `forward` (L114), `DeepseekV32Model` (L137), `__init__` (L140), `embed_input_ids` (L201), `forward` (L204), `load_weights` (L250). |
| [`vllm/models/deepseek_v32/amd/mtp.py#L46`](../../../../OSS/vllm/vllm/models/deepseek_v32/amd/mtp.py#L46) | Python implementation module: DeepseekV32MultiTokenPredictorLayer, __init__, forward, DeepseekV32MultiTokenPredictor, __init__, set_skip_topk. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `DeepseekV32MultiTokenPredictorLayer` (L46), `__init__` (L47), `forward` (L74), `DeepseekV32MultiTokenPredictor` (L101), `__init__` (L102), `set_skip_topk` (L125), `compact_topk_indices` (L131), `embed_input_ids` (L140). |
| [`vllm/models/deepseek_v32/amd/rocm.py#L27`](../../../../OSS/vllm/vllm/models/deepseek_v32/amd/rocm.py#L27) | Python implementation module: DeepseekV32ROCmIndexerCache, get_attn_backend, uses_shuffled_layout, DeepseekV32ROCmIndexer, DeepseekV32MLAAttention, __init__. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `DeepseekV32ROCmIndexerCache` (L27), `get_attn_backend` (L28), `uses_shuffled_layout` (L32), `DeepseekV32ROCmIndexer` (L38), `DeepseekV32MLAAttention` (L42), `__init__` (L45), `forward` (L70), `_compute_ql_nope` (L99). |
| [`vllm/models/deepseek_v32/attention.py#L56`](../../../../OSS/vllm/vllm/models/deepseek_v32/attention.py#L56) | Python implementation module: DeepseekV32Indexer, __init__, process_weights_after_loading, DeepseekV32Attention, __init__, _should_prepare_mqa_query. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `DeepseekV32Indexer` (L56), `__init__` (L59), `process_weights_after_loading` (L120), `DeepseekV32Attention` (L124), `__init__` (L129), `_should_prepare_mqa_query` (L287), `process_weights_after_loading` (L299), `forward` (L306). |
| [`vllm/models/deepseek_v32/common/__init__.py#L1`](../../../../OSS/vllm/vllm/models/deepseek_v32/common/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/deepseek_v32/common/kernels.py#L30`](../../../../OSS/vllm/vllm/models/deepseek_v32/common/kernels.py#L30) | Quantize float32 values to FP8 E4M3 with a ue8m0 (power-of-2) scale. **Symbols:** `_dummy` (L30), `_rms_norm` (L40), `_get_cos_sin` (L49), `_fp8_ue8m0_quantize` (L64), `_fp8_quant_and_cache_write` (L79), `_fused_norm_rope_kernel` (L123), `fused_norm_rope` (L518), `_fused_q_kernel` (L750). |
| [`vllm/models/deepseek_v32/nvidia/__init__.py#L1`](../../../../OSS/vllm/vllm/models/deepseek_v32/nvidia/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/deepseek_v32/nvidia/glm52_low_latency_gemm.py#L44`](../../../../OSS/vllm/vllm/models/deepseek_v32/nvidia/glm52_low_latency_gemm.py#L44) | GLM-5.2 decode GEMM selection for unquantized BF16 on SM100/SM103/SM107. **Symbols:** `GLM52ProjectionSpec` (L44), `build_plan` (L51), `_warp_splitk_rows` (L107), `_low_latency_table` (L374), `_is_supported_row_major` (L385), `_runtime_ok` (L389), `_warp_splitk_module` (L404), `_run_warp_splitk` (L415). |
| [`vllm/models/deepseek_v32/nvidia/model.py#L59`](../../../../OSS/vllm/vllm/models/deepseek_v32/nvidia/model.py#L59) | DSA causal LM — DeepSeek V2/V3 orchestration with the DSA backbone. **Symbols:** `DeepseekV32DecoderLayer` (L59), `__init__` (L60), `forward` (L121), `DeepseekV32Model` (L173), `__init__` (L176), `embed_input_ids` (L260), `forward` (L263), `load_weights` (L366). |
| [`vllm/models/deepseek_v32/nvidia/mtp.py#L59`](../../../../OSS/vllm/vllm/models/deepseek_v32/nvidia/mtp.py#L59) | Python implementation module: DeepseekV32MultiTokenPredictorLayer, __init__, forward, DeepseekV32MultiTokenPredictor, __init__, set_skip_topk. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `DeepseekV32MultiTokenPredictorLayer` (L59), `__init__` (L60), `forward` (L98), `DeepseekV32MultiTokenPredictor` (L165), `__init__` (L166), `set_skip_topk` (L193), `compact_topk_indices` (L200), `embed_input_ids` (L209). |
| [`vllm/models/deepseek_v32/nvidia/ops/__init__.py#L1`](../../../../OSS/vllm/vllm/models/deepseek_v32/nvidia/ops/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/deepseek_v32/nvidia/ops/fused_q_cutedsl.py#L15`](../../../../OSS/vllm/vllm/models/deepseek_v32/nvidia/ops/fused_q_cutedsl.py#L15) | Python implementation module: _make_fake_tensor, is_fused_q_cutedsl_supported, fused_q_cutedsl, FusedQKernel, __init__, __call__. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_make_fake_tensor` (L15), `is_fused_q_cutedsl_supported` (L28), `fused_q_cutedsl` (L57), `FusedQKernel` (L116), `__init__` (L117), `__call__` (L147), `kernel` (L192), `mqa` (L249). |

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

**Coverage ledger:** 14 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
