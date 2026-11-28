# Vllm / V1 / Watermarking

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 10

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/watermarking` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/watermarking/__init__.py#L1`](../../../../OSS/vllm/vllm/v1/watermarking/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/v1/watermarking/detector.py#L14`](../../../../OSS/vllm/vllm/v1/watermarking/detector.py#L14) | Python implementation module: WatermarkDetection, WatermarkDetector, __init__, detect, _prepare_inputs, _score_tokens. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `WatermarkDetection` (L14), `WatermarkDetector` (L21), `__init__` (L22), `detect` (L36), `_prepare_inputs` (L52), `_score_tokens` (L82), `_aggregate_scores` (L88), `_get_p_value` (L92). |
| [`vllm/v1/watermarking/factory.py#L12`](../../../../OSS/vllm/vllm/v1/watermarking/factory.py#L12) | Python implementation module: create_watermarker. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `create_watermarker` (L12). |
| [`vllm/v1/watermarking/gpu_sampler.py#L20`](../../../../OSS/vllm/vllm/v1/watermarking/gpu_sampler.py#L20) | Python implementation module: GPUWatermarkSampler, __init__, add_request, apply_staged_writes, _sample_random, _get_repeated_contexts. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `GPUWatermarkSampler` (L20), `__init__` (L21), `add_request` (L39), `apply_staged_writes` (L49), `_sample_random` (L53), `_get_repeated_contexts` (L120), `_get_contexts` (L145). |
| [`vllm/v1/watermarking/gumbel.py#L25`](../../../../OSS/vllm/vllm/v1/watermarking/gumbel.py#L25) | Gumbel-max watermark generation and detection primitives. **Symbols:** `_gamma_survival_integer_shape` (L25), `GumbelWatermarker` (L43), `__init__` (L44), `context_width` (L56), `_sample_watermarked` (L59), `_try_sample_mixed` (L76), `_try_sample_block` (L105), `DualKeyGumbelWatermarker` (L142). |
| [`vllm/v1/watermarking/prfs/__init__.py#L9`](../../../../OSS/vllm/vllm/v1/watermarking/prfs/__init__.py#L9) | Python implementation module: create_prf. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `create_prf` (L9). |
| [`vllm/v1/watermarking/prfs/base.py#L11`](../../../../OSS/vllm/vllm/v1/watermarking/prfs/base.py#L11) | Python implementation module: WatermarkPRF, uniform, uint32_to_uniform. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `WatermarkPRF` (L11), `uniform` (L13), `uint32_to_uniform` (L17). |
| [`vllm/v1/watermarking/prfs/philox.py#L19`](../../../../OSS/vllm/vllm/v1/watermarking/prfs/philox.py#L19) | Philox4x32-10 as defined by https://doi.org/10.1145/2063384.2063405. **Symbols:** `_mulhilo32` (L19), `_philox4x32_10` (L37), `_philox_uniform` (L58), `PhiloxPRF` (L131), `__init__` (L136), `uniform` (L141). |
| [`vllm/v1/watermarking/spec_decode.py#L21`](../../../../OSS/vllm/vllm/v1/watermarking/spec_decode.py#L21) | Return the Philox recovery key. **Symbols:** `DraftWatermarker` (L21), `__init__` (L22), `prepare` (L53), `_sampling_state` (L69), `sample` (L105), `sample_block` (L168), `by_step` (L205), `create_speculative_target_watermarker` (L231). |
| [`vllm/v1/watermarking/watermarker.py#L15`](../../../../OSS/vllm/vllm/v1/watermarking/watermarker.py#L15) | A watermarker compatible with standard speculative rejection sampling. **Symbols:** `WatermarkSample` (L15), `RandomSampler` (L21), `__call__` (L32), `DraftContextState` (L49), `Watermarker` (L60), `context_width` (L63), `sample` (L66), `_sample_watermarked` (L94). |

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

**Coverage ledger:** 10 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
