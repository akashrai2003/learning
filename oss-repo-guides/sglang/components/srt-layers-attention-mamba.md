# SRT layers: attention / mamba

**Scope:** python/sglang/srt/layers/attention/mamba · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/mamba/causal_conv1d.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/causal_conv1d.py#L37-L61) | .py | defines: _get_seq_lens_cpu, causal_conv1d_fn, causal_conv1d_update |
| [python/sglang/srt/layers/attention/mamba/mamba.py :L74-L98](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/mamba.py#L74-L98) | .py | defines: mamba_v2_sharded_weight_loader, MambaMixer2 |
| [python/sglang/srt/layers/attention/mamba/mamba1.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/mamba1.py#L69-L93) | .py | doc: Mamba-1 (selective-scan) SSM mixer for SGLang, e.g. Falcon-Mamba. defines: rms_normalize, MambaMixer1 |
| [python/sglang/srt/layers/attention/mamba/mamba2_metadata.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/mamba2_metadata.py#L31-L55) | .py | defines: ForwardStateSlots, ForwardMetadata, Mamba2Metadata |
| [python/sglang/srt/layers/attention/mamba/mixer2_rms_norm_gated.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/mixer2_rms_norm_gated.py#L20-L44) | .py | defines: Mixer2RMSNormGated |
| [python/sglang/srt/layers/attention/mamba/prefill_track_metadata.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/prefill_track_metadata.py#L12-L36) | .py | doc: Host-side row selection for prefill state snapshots. defines: PrefillTrackPlan, build_prefill_track_plan |
| [python/sglang/srt/layers/attention/mamba/replay_state_indices_validator.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/attention/mamba/replay_state_indices_validator.py#L13-L37) | .py | doc: Debug validation for Mamba CUDA-graph replay state indices. defines: validate_replay_state_indices_cpu |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
