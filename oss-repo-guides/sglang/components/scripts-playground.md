# scripts: playground

**Scope:** scripts/playground · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Build, CI, release and repository maintenance workflows encode project assumptions. Trace inputs, environment and generated outputs before changing them.

## How the files collaborate

Trace the trigger or command entry, environment variables/secrets, called scripts and generated artifacts. CI configuration is executable control flow: permissions, matrix expansion, conditional skips and failure propagation determine which code is validated.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [scripts/playground/bench_speculative.py :L34-L58](../../../../OSS/sglang/scripts/playground/bench_speculative.py#L34-L58) | .py | doc: Usage: defines: node0_print, FakeTokenizer, send_one_batch, main |
| [scripts/playground/disaggregation/cli-logprob.py :L1-L22](../../../../OSS/sglang/scripts/playground/disaggregation/cli-logprob.py#L1-L22) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/disaggregation/cli-so.py :L1-L25](../../../../OSS/sglang/scripts/playground/disaggregation/cli-so.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/disaggregation/cli.py :L1-L25](../../../../OSS/sglang/scripts/playground/disaggregation/cli.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/export_deepseek_nextn.py :L18-L42](../../../../OSS/sglang/scripts/playground/export_deepseek_nextn.py#L18-L42) | .py | doc: Export NextN layer for DeepSeek-V3/R1 model. The exported model can be used for speculative decoding. defines: get_nextn_layer_id, update_and_save_config, copy_non_safetensors_files, e… |
| [scripts/playground/frontend_reasoning.ipynb :L1-L25](../../../../OSS/sglang/scripts/playground/frontend_reasoning.ipynb#L1-L25) | .ipynb | .ipynb file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/playground/launch_pr_babysitters.sh :L1-L25](../../../../OSS/sglang/scripts/playground/launch_pr_babysitters.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/playground/load_tokenizer.py :L1-L14](../../../../OSS/sglang/scripts/playground/load_tokenizer.py#L1-L14) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/long_context_example.py :L1-L25](../../../../OSS/sglang/scripts/playground/long_context_example.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/lora/analyzer.py :L1-L25](../../../../OSS/sglang/scripts/playground/lora/analyzer.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/lora/lora_hf_play.py :L1-L25](../../../../OSS/sglang/scripts/playground/lora/lora_hf_play.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/lora/lora_vllm_play.py :L1-L25](../../../../OSS/sglang/scripts/playground/lora/lora_vllm_play.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [scripts/playground/reference_hf.py :L45-L69](../../../../OSS/sglang/scripts/playground/reference_hf.py#L45-L69) | .py | doc: Usage: python3 scripts/playground/reference_hf.py --model-path MODEL_PATH --model-type {text,vlm} [--max-new-tokens NUM] [--dtype DTYPE] defines: vlm_text_with_image, normal_text, synt… |
| [scripts/playground/replay_request_dump.py :L25-L49](../../../../OSS/sglang/scripts/playground/replay_request_dump.py#L25-L49) | .py | doc: Usage: defines: normalize_mm_data_item, normalize_mm_data, normalize_request_data, read_records, run_one_request_internal, run_one_request, main |
| [scripts/playground/router/test_tree.py :L10-L34](../../../../OSS/sglang/scripts/playground/router/test_tree.py#L10-L34) | .py | defines: TestMultiTenantRadixTree |
| [scripts/playground/router/tree.py :L6-L30](../../../../OSS/sglang/scripts/playground/router/tree.py#L6-L30) | .py | defines: Node, shared_prefix_length, MultiTenantRadixTree |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
