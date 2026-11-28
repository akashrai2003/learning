# Diffusion runtime: realtime

**Scope:** python/sglang/multimodal_gen/runtime/realtime · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/realtime/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/realtime/__init__.py#L1-L25) | .py | doc: session-scoped realtime state, control signals, and runtime-only helpers |
| [python/sglang/multimodal_gen/runtime/realtime/control_signals.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/realtime/control_signals.py#L42-L66) | .py | doc: Realtime control signal primitives. defines: ControlSignal, ControlStateTransition, ControlSignalSamplingParams, ParsedControlEventPayload, parse_control_event_payload, _control_state_… |
| [python/sglang/multimodal_gen/runtime/realtime/lingbot_world.py :L1-L11](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/realtime/lingbot_world.py#L1-L11) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/realtime/nomas.py :L1-L9](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/realtime/nomas.py#L1-L9) | .py | doc: Names shared by the Nomas realtime adapter (HTTP process) and pipeline (worker). |
| [python/sglang/multimodal_gen/runtime/realtime/session.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/realtime/session.py#L13-L37) | .py | defines: BaseRealtimeState, RealtimeSession, RealtimeSessionCache |
| [python/sglang/multimodal_gen/runtime/realtime/video.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/realtime/video.py#L28-L52) | .py | defines: build_raw_rgb_frame_batches, _tensor_sample_to_rgb24_array |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
