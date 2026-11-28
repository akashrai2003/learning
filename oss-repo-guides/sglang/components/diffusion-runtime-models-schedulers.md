# Diffusion runtime: models/schedulers

**Scope:** python/sglang/multimodal_gen/runtime/models/schedulers · **Tracked files:** 14 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/models/schedulers/base.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/base.py#L10-L34) | .py | defines: BaseScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/flow_match_pair.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/flow_match_pair.py#L13-L37) | .py | defines: FlowMatchScheduler, FlowMatchPairScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/hunyuan3d_scheduler.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/hunyuan3d_scheduler.py#L16-L40) | .py | defines: Hunyuan3DFlowMatchSchedulerOutput, Hunyuan3DFlowMatchEulerDiscreteScheduler, Hunyuan3DConsistencyFlowMatchSchedulerOutput, Hunyuan3DConsistencyFlowMatchEulerDiscreteScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/kandinsky6_piflow.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/kandinsky6_piflow.py#L28-L52) | .py | doc: Diffusers scheduler for distilled Kandinsky 6 PiFlow checkpoints. defines: shift_timesteps, PiflowScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/moss_image.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/moss_image.py#L40-L64) | .py | defines: MOSSImageScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_comfyui_passthrough.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_comfyui_passthrough.py#L21-L45) | .py | doc: Pass-through scheduler for ComfyUI integration. defines: ComfyUIPassThroughSchedulerOutput, ComfyUIPassThroughScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_dpm_solver_multistep.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_dpm_solver_multistep.py#L23-L47) | .py | defines: DPMSolverMultistepScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_flow_match_euler_discrete.py :L44-L68](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_flow_match_euler_discrete.py#L44-L68) | .py | defines: FlowMatchEulerDiscreteSchedulerOutput, FlowMatchEulerDiscreteScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_flow_unipc_multistep.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_flow_unipc_multistep.py#L29-L53) | .py | defines: FlowUniPCMultistepScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_helios.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_helios.py#L25-L49) | .py | doc: Helios scheduler implementing flow-matching with UniPC/Euler solvers. defines: HeliosSchedulerOutput, HeliosSchedulerConfig, HeliosScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_self_forcing_flow_match.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_self_forcing_flow_match.py#L15-L39) | .py | defines: SelfForcingFlowMatchSchedulerOutput, SelfForcingFlowMatchScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_unipc_multistep.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/scheduling_unipc_multistep.py#L49-L73) | .py | defines: betas_for_alpha_bar, rescale_zero_terminal_snr, UniPCMultistepScheduler |
| [python/sglang/multimodal_gen/runtime/models/schedulers/sigma_schedule.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/sigma_schedule.py#L16-L40) | .py | defines: SigmaScheduleMixin |
| [python/sglang/multimodal_gen/runtime/models/schedulers/unipc.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/schedulers/unipc.py#L8-L32) | .py | defines: compute_unipc_bh_coefficients, unipc_predictor_step, UniPCSchedulerMixin |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
