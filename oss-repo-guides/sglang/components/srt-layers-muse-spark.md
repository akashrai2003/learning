# SRT layers: muse spark

**Scope:** python/sglang/srt/layers/muse_spark · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/muse_spark/__init__.py](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/muse_spark/muse_spark_audio.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_audio.py#L15-L39) | .py | doc: Torch-native waveform encoder used by Muse 1.2 Omni checkpoints. defines: RMSNorm, patchify, Patchifier, DepthwiseCausalConv, Block, AudioEncoder |
| [python/sglang/srt/layers/muse_spark/muse_spark_bf16_moe.py :L59-L83](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_bf16_moe.py#L59-L83) | .py | doc: BF16 routed experts for Muse Spark, on FlashInfer's TRT-LLM MoE kernel. defines: _trtllm_bf16_moe_supported, _triton_bf16_moe_supported, MuseSpark1xBf16Experts |
| [python/sglang/srt/layers/muse_spark/muse_spark_fp4_moe.py :L58-L82](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_fp4_moe.py#L58-L82) | .py | doc: Packed NVFP4 routed experts for Muse Spark, on public SGLang + FlashInfer. defines: _resolve_moe_runner_backend, _DirectDispatcher, MuseSpark1xFp4Experts, finalize_expert_tp, finalize_… |
| [python/sglang/srt/layers/muse_spark/muse_spark_int4_moe.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_int4_moe.py#L13-L37) | .py | defines: MuseSpark1xInt4Experts |
| [python/sglang/srt/layers/muse_spark/muse_spark_layers.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_layers.py#L25-L49) | .py | doc: Small, torch-native layer primitives used by the Muse Spark model. defines: GainCenterType, calculate_gain_center, MuseSpark1xRMSNorm, MuseSpark1xRMSNormWithInputScale, MuseSpark1xResi… |
| [python/sglang/srt/layers/muse_spark/muse_spark_megamoe.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_megamoe.py#L30-L54) | .py | doc: Optional Muse Spark MegaMoE adapter for sequence-sharded BF16 prefill. defines: _dimensions, _gemm_shapes, _check_canonical_weights, _same_weight_storage, bind_megamoe_shared_weights, … |
| [python/sglang/srt/layers/muse_spark/muse_spark_navit.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_navit.py#L30-L54) | .py | doc: NaViT vision encoder for Muse 1.2 Omni. defines: pad_navit_for_unaligned_cpu_tp, _rope_frequencies, _patch_grid_positions, _apply_rope, _cached_rope_frequencies, _cached_grid_positions… |
| [python/sglang/srt/layers/muse_spark/muse_spark_nvfp4_moe.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/layers/muse_spark/muse_spark_nvfp4_moe.py#L16-L40) | .py | doc: Muse-specific gated alignment for FlashInfer's TRT-LLM FP4 MoE kernel. defines: _align_fp4_moe_weights_for_flashinfer_trtllm, MuseSparkNvFp4FusedMoEMethod |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
