# Diffusion tests: unit/model-lingbot

**Scope:** python/sglang/multimodal_gen/test/unit/model-lingbot · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_lingbot_video_moe.py :L95-L119](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lingbot_video_moe.py#L95-L119) | .py | defines: test_moe_path_resolves_moe_configs, test_router_bias_shifts_selection_but_not_gate_weights, _sdpa, _real_attention, test_attention_isolates_samples_across_batch, test_attention_for… |
| [python/sglang/multimodal_gen/test/unit/test_lingbot_video_moe_rewriter.py :L44-L68](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lingbot_video_moe_rewriter.py#L44-L68) | .py | defines: test_rewrite_mode_follows_the_request_shape, test_structured_captions_skip_rewriting, test_expand_prompt_carries_the_duration_for_video_modes, test_expand_prompt_matches_the_captio… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
