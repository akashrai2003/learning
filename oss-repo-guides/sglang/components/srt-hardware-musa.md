# Hardware backend: musa

**Scope:** python/sglang/srt/hardware_backend/musa · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Platform adapters implement shared worker, attention, memory, and kernel contracts. Trace capability detection through backend selection and a device-specific test.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hardware_backend/musa/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/musa/attention/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/attention/__init__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/musa/attention/flashattention_backend.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/attention/flashattention_backend.py#L44-L68) | .py | defines: _compute_scheduler_metadata, flash_attn_with_kvcache, MusaFlashAttentionBackend, MusaFlashAttentionMultiStepBackend |
| [python/sglang/srt/hardware_backend/musa/kernels/topk.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/kernels/topk.py#L11-L35) | .py | defines: tanh, topk_softmax_triton_kernel, topk_softmax, topk_sigmoid_triton_kernel, topk_sigmoid |
| [python/sglang/srt/hardware_backend/musa/layers/utils/__init__.py](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/layers/utils/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/musa/layers/utils/cp_utils.py :L12-L22](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/layers/utils/cp_utils.py#L12-L22) | .py | defines: musa_cp_attn_forward_extend |
| [python/sglang/srt/hardware_backend/musa/utils/patch_torch.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/hardware_backend/musa/utils/patch_torch.py#L23-L47) | .py | defines: _replace_device_repr, patch_fx_custom_device |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
