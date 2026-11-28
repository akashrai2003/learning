# Diffusion runtime: models/adapter

**Scope:** python/sglang/multimodal_gen/runtime/models/adapter · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/models/adapter/anima.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/adapter/anima.py#L18-L42) | .py | doc: Anima's learned T5-token queries over Qwen3 text states. defines: AnimaConditionerAttention, AnimaConditionerBlock, AnimaTextConditioner |
| [python/sglang/multimodal_gen/runtime/models/adapter/ltx_2_connector.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/adapter/ltx_2_connector.py#L19-L43) | .py | defines: apply_interleaved_rotary_emb, apply_split_rotary_emb, _ltx2_connector_rope_freq_grid_np, LTX2Attention, LTX2RotaryPosEmbed1d, LTX2TransformerBlock1d, LTX2ConnectorTransformer1d, LT… |
| [python/sglang/multimodal_gen/runtime/models/adapter/ltx_2_duration_head.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/adapter/ltx_2_duration_head.py#L20-L44) | .py | doc: LTX-2.5 duration head. defines: LTX2DurationAttentionPooler, LTX2DurationHead |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
