# SGLang router: src/tokenizer

**Scope:** sgl-router/src/tokenizer · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/tokenizer/adapter.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/tokenizer/adapter.rs#L18-L42) | .rs | Rust declarations: load, load_with, resolve, engine_keeps_normalizer, PromptAffixes, apply, prompt_affixes, build, with_l1, GuardedFastTiktoken |
| [sgl-router/src/tokenizer/chat_formatter.rs :L24-L48](../../../../OSS/sglang/sgl-router/src/tokenizer/chat_formatter.rs#L24-L48) | .rs | Rust declarations: ChatTemplateKwargs, ChatFormatter, media_placeholders, load, load_from, attach_deepseek_tokenizer, from_tokenizer_config, from_tokenizer_config_with_type, kimi_native, de… |
| [sgl-router/src/tokenizer/kimi.rs :L12-L35](../../../../OSS/sglang/sgl-router/src/tokenizer/kimi.rs#L12-L35) | .rs | Rust declarations: encode |
| [sgl-router/src/tokenizer/mod.rs :L3-L27](../../../../OSS/sglang/sgl-router/src/tokenizer/mod.rs#L3-L27) | .rs | Rust declarations: adapter, chat_formatter, kimi, prompt, stats, ForwardingScope, InputIdsForwarding, ChatFormatterEntry, new, log_fallback |
| [sgl-router/src/tokenizer/prompt.rs :L8-L32](../../../../OSS/sglang/sgl-router/src/tokenizer/prompt.rs#L8-L32) | .rs | Rust declarations: RequestTokens, has_caller_input_ids, request_tokens_for, tokenize_text, extract_prompt_text_from_value |
| [sgl-router/src/tokenizer/stats.rs :L12-L36](../../../../OSS/sglang/sgl-router/src/tokenizer/stats.rs#L12-L36) | .rs | Rust declarations: EncodeBackend, is_tiktoken, as_str, L1State, as_str, L1Counters, TokenizerStats, backend, l1_state, l1_tokens |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
