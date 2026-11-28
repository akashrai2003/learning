# Diffusion tests: unit/model-praxis

**Scope:** python/sglang/multimodal_gen/test/unit/model-praxis · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_praxis_bimanual.py :L212-L236](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_praxis_bimanual.py#L212-L236) | .py | doc: The bimanual (YAM) rig of Praxis-1: config, canvas, proprio, actions, session and request conversion. defines: _stats, _quat, _pose8, _views, _obs, test_yam_config_selects_the_bimanual… |
| [python/sglang/multimodal_gen/test/unit/test_praxis_dit.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_praxis_dit.py#L18-L42) | .py | defines: _tiny_arch, _tiny_model, test_window_mask_lets_a_chunk_read_only_its_past, test_expert_cross_mask_reads_clean_frames_before_its_chunk, test_encoder_positions_put_text_before_video_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
