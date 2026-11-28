# Manual tests: lora

**Scope:** test/manual/lora · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/lora/check_spec_baseline_divergence.py :L65-L89](../../../../OSS/sglang/test/manual/lora/check_spec_baseline_divergence.py#L65-L89) | .py | doc: Does a spec-on vs spec-off divergence need LoRA at all? defines: launch, gen |
| [test/manual/lora/run_spec_lora_matrix.py :L231-L255](../../../../OSS/sglang/test/manual/lora/run_spec_lora_matrix.py#L231-L255) | .py | doc: Manual validation harness: multi-adapter LoRA + EAGLE-family speculative decoding. defines: log, materialize_adapter, check_adapter_supported, adapter_lm_head_keys, write_adapter_varia… |
| [test/manual/lora/test_lora_backend.py :L32-L56](../../../../OSS/sglang/test/manual/lora/test_lora_backend.py#L32-L56) | .py | defines: TestLoRABackend |
| [test/manual/lora/test_lora_cuda_graph.py :L46-L70](../../../../OSS/sglang/test/manual/lora/test_lora_cuda_graph.py#L46-L70) | .py | defines: TestLoRACudaGraph |
| [test/manual/lora/test_lora_llama4.py :L22-L46](../../../../OSS/sglang/test/manual/lora/test_lora_llama4.py#L22-L46) | .py | defines: TestLlama4LoRA |
| [test/manual/lora/test_lora_ops.py :L24-L48](../../../../OSS/sglang/test/manual/lora/test_lora_ops.py#L24-L48) | .py | defines: TestLoraOps |
| [test/manual/lora/test_lora_spec_decoding.py :L26-L50](../../../../OSS/sglang/test/manual/lora/test_lora_spec_decoding.py#L26-L50) | .py | defines: TestLoRASpecDecoding |
| [test/manual/lora/test_lora_tuning_config.py :L27-L51](../../../../OSS/sglang/test/manual/lora/test_lora_tuning_config.py#L27-L51) | .py | doc: Unit tests for LoRA CSGMV tuning config loading. defines: TestLoraConfigFileName, TestLoraConfigLoading, TestConfigSelection |
| [test/manual/lora/test_lora_xpu_basics.py :L96-L120](../../../../OSS/sglang/test/manual/lora/test_lora_xpu_basics.py#L96-L120) | .py | doc: Core LoRA serving features: accuracy against HF+PEFT, multi-adapter batching, defines: lora_temp_dir, _cleanup_lora_temp_dirs, create_attention_lora_adapter, synth_adapter_path, synth_… |
| [test/manual/lora/test_torch_backend.py :L12-L36](../../../../OSS/sglang/test/manual/lora/test_torch_backend.py#L12-L36) | .py | defines: TestTorchNativeLoRABackend |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
