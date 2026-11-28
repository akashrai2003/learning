# Diffusion package: .agents

**Scope:** python/sglang/multimodal_gen/.agents · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Diffusion support, examples, benchmarks and package metadata support separate pipeline workflows; follow their concrete entrypoint and consumer.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/.agents/skills/add-diffusion-model/SKILL.md :L6-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/add-diffusion-model/SKILL.md#L6-L30) | .md | Headings: Add a Diffusion Model to SGLang; 1. Read the reference before writing code; 2. Pick the smallest change; 3. Choose the pipeline shape; Coupled multimodal models |
| [python/sglang/multimodal_gen/.agents/skills/add-diffusion-model/references/testing-and-accuracy.md :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/add-diffusion-model/references/testing-and-accuracy.md#L1-L25) | .md | Headings: Testing And Accuracy; Test Placement; Component Accuracy When Adding A GPU Case; Follow-up Scope |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/SKILL.md :L6-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/SKILL.md#L6-L30) | .md | Headings: SGLang Diffusion Benchmark and Profile; Preflight; Native Backend Gate; Main Reference; Opportunity Discovery Rule |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/benchmark-and-profile.md :L6-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/benchmark-and-profile.md#L6-L30) | .md | Headings: SGLang Diffusion Benchmark and Profile Guide; Scope; Prerequisites; Required for correctly attributed stage-level denoise/decode timings. The; checked-in benchmark helper sets thi… |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/existing-fast-paths.md :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/existing-fast-paths.md#L1-L25) | .md | Headings: SGLang Diffusion Fast Paths |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/scripts/bench_diffusion_denoise.py :L111-L135](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/scripts/bench_diffusion_denoise.py#L111-L135) | .py | doc: End-to-end denoise-stage benchmark presets for SGLang Diffusion. defines: _sha256_file, required_gpus_for_model, model_nightly_case_id, _safe_cache_component, _resolve_seed_hub_cache, … |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/scripts/diffusion_skill_env.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-benchmark-profile/scripts/diffusion_skill_env.py#L15-L39) | .py | defines: get_repo_root, get_assets_dir, get_output_dir, ensure_dir, check_write_access, _run_nvidia_smi, get_gpu_inventory, get_busy_gpu_uuids … |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-cache-dit/SKILL.md :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-cache-dit/SKILL.md#L7-L31) | .md | Headings: SGLang Diffusion × Cache-DiT Integration; GATE CHECK (confirm before starting); 1. Integration map (4 files on the sglang side); 2. Standard six steps to add a cache knob (DMD as … |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-cache-dit/references/block_adapter.md :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-cache-dit/references/block_adapter.md#L1-L25) | .md | Headings: BlockAdapter Reference; 1. Cache Integration: BlockAdapter + ForwardPattern; 1.1 Concept; 1.2 ForwardPattern — The 6 Block I/O Contracts; 1.3 BlockAdapter Parameters |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-modelopt-quant/SKILL.md :L6-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-modelopt-quant/SKILL.md#L6-L30) | .md | Headings: SGLang Diffusion ModelOpt Quant; Overview; Core Rules; Read First; What SGLang Supports Here |
| [python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-performance/SKILL.md :L6-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/.agents/skills/sglang-diffusion-performance/SKILL.md#L6-L30) | .md | Headings: SGLang Diffusion Performance Tuning; Start from the model's cookbook page; Native Backend Gate; Section 1: Output-Preserving Options; Choosing what goes in `--layerwise-offload-co… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
