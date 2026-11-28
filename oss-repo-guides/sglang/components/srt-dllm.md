# SRT dllm

**Scope:** python/sglang/srt/dllm · **Tracked files:** 10 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/dllm/algorithm/__init__.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/dllm/algorithm/__init__.py#L10-L34) | .py | defines: import_algorithms, get_algorithm_cls, get_algorithm |
| [python/sglang/srt/dllm/algorithm/base.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/dllm/algorithm/base.py#L30-L54) | .py | defines: DllmAlgorithm |
| [python/sglang/srt/dllm/algorithm/gemma4_renoise.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/dllm/algorithm/gemma4_renoise.py#L27-L51) | .py | defines: _denoiser_statistics, _use_split_denoiser_statistics, _denoiser_statistics_cuda, _sample_denoiser, Gemma4Renoise |
| [python/sglang/srt/dllm/algorithm/joint_threshold.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/dllm/algorithm/joint_threshold.py#L15-L39) | .py | defines: joint_threshold_update_step_vectorized, JointThreshold |
| [python/sglang/srt/dllm/algorithm/joint_threshold_indel.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/dllm/algorithm/joint_threshold_indel.py#L11-L35) | .py | defines: JointThresholdInDel |
| [python/sglang/srt/dllm/algorithm/low_confidence.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/dllm/algorithm/low_confidence.py#L10-L34) | .py | defines: LowConfidence |
| [python/sglang/srt/dllm/attention.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/dllm/attention.py#L30-L54) | .py | doc: dLLM FA4 compute and graph workspaces over Triton paged-cache metadata. defines: _DenseKVWorkspace, DllmWindowGraphVariants, DllmFlashAttention |
| [python/sglang/srt/dllm/config.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/dllm/config.py#L8-L32) | .py | defines: DllmConfig |
| [python/sglang/srt/dllm/mixin/req.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/dllm/mixin/req.py#L13-L37) | .py | defines: DllmReqPhase, ReqDllmMixin |
| [python/sglang/srt/dllm/mixin/scheduler.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/dllm/mixin/scheduler.py#L29-L53) | .py | defines: SchedulerDllmMixin, DllmManager |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
