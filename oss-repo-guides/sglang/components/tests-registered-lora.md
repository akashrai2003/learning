# Registered tests: lora

**Scope:** test/registered/lora · **Tracked files:** 19 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/lora/test_embedding_lora_support.py :L34-L58](../../../../OSS/sglang/test/registered/lora/test_embedding_lora_support.py#L34-L58) | .py | doc: LoRA embedding parity against an independent Hugging Face oracle. defines: TestEmbeddingLoRAParity |
| [test/registered/lora/test_lora_deepseek_v3_base_logprob_diff.py :L52-L76](../../../../OSS/sglang/test/registered/lora/test_lora_deepseek_v3_base_logprob_diff.py#L52-L76) | .py | doc: Regression test for DeepSeek-V3.1-Base MLA LoRA logprob accuracy. defines: TestLoRADeepSeekV3BaseLogprobDiff |
| [test/registered/lora/test_lora_gpt_oss_20b_logprob_diff.py :L55-L79](../../../../OSS/sglang/test/registered/lora/test_lora_gpt_oss_20b_logprob_diff.py#L55-L79) | .py | doc: Regression test for gpt-oss-20b LoRA logprob accuracy. defines: TestLoRAGptOss20BLogprobDiff |
| [test/registered/lora/test_lora_hf_sgl_logprob_diff.py :L57-L81](../../../../OSS/sglang/test/registered/lora/test_lora_hf_sgl_logprob_diff.py#L57-L81) | .py | doc: SGLang+LoRA must match HuggingFace+PEFT: top-5 prefill and decode logprobs defines: TestLoRAHFSGLLogprobDifference |
| [test/registered/lora/test_lora_kimi_k25_logprob_diff.py :L52-L76](../../../../OSS/sglang/test/registered/lora/test_lora_kimi_k25_logprob_diff.py#L52-L76) | .py | doc: Regression test for Kimi-K2.5 (VLM + MLA + MoE) LoRA logprob accuracy. defines: TestLoRAKimiK25LogprobDiff |
| [test/registered/lora/test_lora_moe_tp_chunked_logprobs.py :L37-L61](../../../../OSS/sglang/test/registered/lora/test_lora_moe_tp_chunked_logprobs.py#L37-L61) | .py | doc: Chunked input logprobs under TP=2 must match the unchunked run: dropped or defines: TestMoELoRATP2ChunkedLogprobs |
| [test/registered/lora/test_lora_moe_tp_logprob_diff.py :L37-L61](../../../../OSS/sglang/test/registered/lora/test_lora_moe_tp_logprob_diff.py#L37-L61) | .py | doc: MoE LoRA under TP=2 must match the vLLM reference: wrong expert-LoRA defines: TestMoELoRATP2Logprobs |
| [test/registered/lora/test_lora_moe_vllm_sgl_logprob_diff.py :L26-L50](../../../../OSS/sglang/test/registered/lora/test_lora_moe_vllm_sgl_logprob_diff.py#L26-L50) | .py | doc: Check MoE LoRA text and logprobs against the recorded vLLM reference. defines: TestMoELoraRegression |
| [test/registered/lora/test_lora_openai_api.py :L27-L51](../../../../OSS/sglang/test/registered/lora/test_lora_openai_api.py#L27-L51) | .py | doc: Unit tests for OpenAI-compatible LoRA adapter selection. defines: MockTokenizerManager, ConcreteServingBase, TestLoRAModelParameter |
| [test/registered/lora/test_lora_overlap_loading.py :L35-L57](../../../../OSS/sglang/test/registered/lora/test_lora_overlap_loading.py#L35-L57) | .py | defines: TestLoRAOverlapLoading |
| [test/registered/lora/test_lora_qwen3.py :L32-L43](../../../../OSS/sglang/test/registered/lora/test_lora_qwen3.py#L32-L43) | .py | defines: TestLoRAQwen3 |
| [test/registered/lora/test_lora_qwen3_5_35b_a3b_logprob_diff.py :L56-L80](../../../../OSS/sglang/test/registered/lora/test_lora_qwen3_5_35b_a3b_logprob_diff.py#L56-L80) | .py | doc: Regression test for Qwen3.5-35B-A3B LoRA logprob accuracy. defines: TestLoRAQwen3_5_35B_A3B_LogprobDiff |
| [test/registered/lora/test_lora_qwen3_5_4b_logprob_diff.py :L48-L72](../../../../OSS/sglang/test/registered/lora/test_lora_qwen3_5_4b_logprob_diff.py#L48-L72) | .py | doc: Regression test for Qwen3.5-4B LoRA logprob accuracy. defines: TestLoRAQwen3_5_4BLogprobDiff |
| [test/registered/lora/test_lora_qwen3_8b_logprob_diff.py :L51-L75](../../../../OSS/sglang/test/registered/lora/test_lora_qwen3_8b_logprob_diff.py#L51-L75) | .py | doc: Regression test for Qwen3-8B LoRA logprob accuracy. defines: attention_backend_kwargs, TestLoRAQwen3_8BLogprobDiff |
| [test/registered/lora/test_lora_spec_decoding.py :L50-L74](../../../../OSS/sglang/test/registered/lora/test_lora_spec_decoding.py#L50-L74) | .py | doc: Multi-adapter EAGLE decoding: adapt the target, never the shared draft. defines: _decode_passes, TestEagle3MultiLoRA |
| [test/registered/lora/test_lora_tp.py :L39-L63](../../../../OSS/sglang/test/registered/lora/test_lora_tp.py#L39-L63) | .py | doc: TP-sharded LoRA A/B weights must reproduce the HF adapter outputs. defines: TestLoRATP |
| [test/registered/lora/test_lora_tp_overlap_loading.py :L43-L67](../../../../OSS/sglang/test/registered/lora/test_lora_tp_overlap_loading.py#L43-L67) | .py | doc: TP-sharded LoRA with the opt-in overlap loader must still match HF. defines: TestLoRATPOverlapLoading |
| [test/registered/lora/test_lora_update.py :L74-L98](../../../../OSS/sglang/test/registered/lora/test_lora_update.py#L74-L98) | .py | doc: Dynamic adapter updates must match an eviction-free startup reference defines: OperationType, Operation, TestCase, create_batch_data, _load, _unload, _forward, LoRAUpdateServerTestSess… |
| [test/registered/lora/test_multi_lora_backend.py :L37-L54](../../../../OSS/sglang/test/registered/lora/test_multi_lora_backend.py#L37-L54) | .py | doc: Mixed-adapter batches, split across LoRA slots, must match HF row by row. defines: TestMultiLoRABackend |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
