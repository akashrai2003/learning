# SRT kernel plugins

**Scope:** python/sglang/srt/kernel_plugins · **Tracked files:** 13 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/kernel_plugins/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/__init__.py#L1-L3) | .py | doc: SGLang's integration of out-of-tree kernel plugins, per hardware: startup checks, |
| [python/sglang/srt/kernel_plugins/amd/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/amd/__init__.py#L1-L6) | .py | doc: Experimental full-forward dispatch for vendor monokernel plugins. |
| [python/sglang/srt/kernel_plugins/amd/binding.py :L67-L91](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/amd/binding.py#L67-L91) | .py | doc: SGLang's binding to the monokernel plugins: the AMD ones behind defines: msa_serves, selected_monokernel, deadline_s, device_isa, _ragged_verify, features_in_use, monokernel_disable_re… |
| [python/sglang/srt/kernel_plugins/nvidia/__init__.py :L1-L7](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/__init__.py#L1-L7) | .py | doc: NVIDIA megakernels: whole-step dispatch for out-of-tree megakernel plugins. |
| [python/sglang/srt/kernel_plugins/nvidia/binding.py :L147-L171](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/binding.py#L147-L171) | .py | doc: SGLang's binding to the NVIDIA megakernel plugins behind --enable-nvidia-megakernel. defines: MlaPoolView, KdaStateView, KdaPoolView, IndexerPoolView, HybridPoolView, PreparationView, … |
| [python/sglang/srt/kernel_plugins/nvidia/dspark_binding.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/dspark_binding.py#L25-L49) | .py | defines: DsparkDraftStrategy, _SpecializedDsparkDraftStrategy, BoundDsparkDraftStrategy, bind_dspark_draft_strategy |
| [python/sglang/srt/kernel_plugins/nvidia/eagle_binding.py :L74-L98](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/eagle_binding.py#L74-L98) | .py | doc: The binding of an EAGLE megakernel whose target mixes GatedDeltaNet and full defines: KvPoolBuffers, MambaPoolBuffers, AttnStepMetadata, GdnStepMetadata, EagleForwardView, LinearPrefil… |
| [python/sglang/srt/kernel_plugins/nvidia/kimi_k31_decode_binding.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/kimi_k31_decode_binding.py#L18-L42) | .py | doc: Host binding for the Kimi K3.1 dense/sparse decode megakernel. defines: K31DecodeGraphVariants, K31DecodeHostBinding |
| [python/sglang/srt/kernel_plugins/nvidia/kimi_k31_dflash_binding.py :L61-L85](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/kimi_k31_dflash_binding.py#L61-L85) | .py | doc: Host binding for the Kimi K3.1 megakernel's DFlash runtime. defines: DFlashRuntime, WorkerMember, DFlashBinding, DFlashGuard, bind_dflash_runtime |
| [python/sglang/srt/kernel_plugins/nvidia/kimi_k31_gb_runtime_optimization.py :L21-L37](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/kimi_k31_gb_runtime_optimization.py#L21-L37) | .py | doc: The process env vars SGLANG_ENABLE_NV_MEGA_RUNTIME_K31_GB_OPTIMIZATION sets. defines: apply_k31_gb_runtime_optimization |
| [python/sglang/srt/kernel_plugins/nvidia/kimi_k31_verify_binding.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/kimi_k31_verify_binding.py#L27-L51) | .py | doc: Kimi K3.1 verify megakernel host binding; only tensors cross into the plugin. defines: covers_short_verify, K31VerifyHostBinding |
| [python/sglang/srt/kernel_plugins/nvidia/kimi_k31_verify_dsa_binding.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/kimi_k31_verify_dsa_binding.py#L24-L48) | .py | doc: Kimi K3.1 sparse verify host binding: dense/sparse/split graph policy and views. defines: _attn_dcp, K31SparseVerifyGraphVariants, K31SparseVerifyHostBinding |
| [python/sglang/srt/kernel_plugins/nvidia/speculative_runtime.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/kernel_plugins/nvidia/speculative_runtime.py#L30-L54) | .py | doc: Provider-neutral defaults for speculative runtime hooks. defines: StockVerifyBatch, default_local_keys, default_post_verify, default_speculative_runtime_hooks |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
