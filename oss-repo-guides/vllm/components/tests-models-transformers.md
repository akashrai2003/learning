# Tests / Models / Transformers

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 10

## Component responsibility

This guide groups the tracked files owned by `tests/models/transformers` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/transformers/__init__.py`](../../../../OSS/vllm/tests/models/transformers/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/models/transformers/fusers/__init__.py`](../../../../OSS/vllm/tests/models/transformers/fusers/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/models/transformers/fusers/test_linear.py#L32`](../../../../OSS/vllm/tests/models/transformers/fusers/test_linear.py#L32) | Regression/integration test surface: SiluAndMulStub, forward, NoDownGLU, __init__, forward. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `SiluAndMulStub` (L32), `forward` (L35), `NoDownGLU` (L40), `__init__` (L43), `forward` (L49), `GLUMLP` (L53), `__init__` (L56), `forward` (L60). |
| [`tests/models/transformers/fusers/test_mla.py#L22`](../../../../OSS/vllm/tests/models/transformers/fusers/test_mla.py#L22) | Regression/integration test surface: _attention, _match, test_discovers_modules_without_q_lora, test_discovers_modules_with_q_lora, test_q_lora_stacks_qkv_a_proj. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_attention` (L22), `_match` (L46), `test_discovers_modules_without_q_lora` (L53), `test_discovers_modules_with_q_lora` (L67), `test_q_lora_stacks_qkv_a_proj` (L80), `test_update_forward_rewrites_real_attention` (L97), `_Norm` (L113), `__init__` (L116). |
| [`tests/models/transformers/fusers/test_moe.py#L18`](../../../../OSS/vllm/tests/models/transformers/fusers/test_moe.py#L18) | Regression/integration test surface: TopKRouter, __init__, forward, SelectionScoredRouter, forward. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TopKRouter` (L18), `__init__` (L21), `forward` (L27), `SelectionScoredRouter` (L35), `forward` (L38), `EpsilonRenormRouter` (L47), `forward` (L50), `UntraceableRouter` (L59). |
| [`tests/models/transformers/fusers/test_rms_norm.py#L16`](../../../../OSS/vllm/tests/models/transformers/fusers/test_rms_norm.py#L16) | Regression/integration test surface: RMSNorm, __init__, _rms, forward, GemmaRMSNorm. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `RMSNorm` (L16), `__init__` (L19), `_rms` (L25), `forward` (L28), `GemmaRMSNorm` (L32), `__init__` (L35), `forward` (L39), `WeightlessRMSNorm` (L43). |
| [`tests/models/transformers/test_backend.py#L59`](../../../../OSS/vllm/tests/models/transformers/test_backend.py#L59) | Regression/integration test surface: enable_pickle, get_model, count_modules, count_fusers, check_implementation. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `enable_pickle` (L59), `get_model` (L64), `count_modules` (L70), `count_fusers` (L74), `check_implementation` (L79), `test_models` (L140), `test_compile_mm_encoder` (L162), `test_eagle3_mm` (L187). |
| [`tests/models/transformers/test_dynamic_rope.py#L41`](../../../../OSS/vllm/tests/models/transformers/test_dynamic_rope.py#L41) | Regression/integration test surface: make_vllm_config, forbid_sync, fail, test_can_enable_torch_compile, test_disable_dynamic_rope_update. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `make_vllm_config` (L41), `forbid_sync` (L46), `fail` (L49), `test_can_enable_torch_compile` (L68), `test_disable_dynamic_rope_update` (L88). |
| [`tests/models/transformers/test_layer_registry.py#L30`](../../../../OSS/vllm/tests/models/transformers/test_layer_registry.py#L30) | Regression/integration test surface: fake_hw_layernorm, resolve_logs, test_falls_back_to_vllm_when_disabled, test_uses_hw_agnostic_when_enabled, test_falls_back_when_symbol_missing. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `fake_hw_layernorm` (L30), `resolve_logs` (L43), `test_falls_back_to_vllm_when_disabled` (L56), `test_uses_hw_agnostic_when_enabled` (L64), `test_falls_back_when_symbol_missing` (L72), `test_falls_back_when_module_missing` (L87), `test_broken_hw_agnostic_module_raises` (L97), `test_act_and_mul_falls_back_for_unknown_activation` (L109). |
| [`tests/models/transformers/test_layer_registry_e2e.py#L16`](../../../../OSS/vllm/tests/models/transformers/test_layer_registry_e2e.py#L16) | Regression/integration test surface: tiny_llama_path, _layer_providers, provider_of, _serve, test_hw_agnostic_matches_vllm_end_to_end. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `tiny_llama_path` (L16), `_layer_providers` (L45), `provider_of` (L50), `_serve` (L70), `test_hw_agnostic_matches_vllm_end_to_end` (L87). |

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
