# Hardware backend: sail

**Scope:** python/sglang/srt/hardware_backend/sail · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Platform adapters implement shared worker, attention, memory, and kernel contracts. Trace capability detection through backend selection and a device-specific test.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hardware_backend/sail/__init__.py](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/sail/attention/__init__.py](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/sail/attention/dsa_backend.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/dsa_backend.py#L27-L51) | .py | defines: SailDSAFlashMLAMetadata, SailDeepseekSparseAttnBackend, SailDeepseekSparseAttnMultiStepBackend |
| [python/sglang/srt/hardware_backend/sail/attention/flash_attention.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/flash_attention.py#L24-L48) | .py | doc: SAIL flash attention operations. defines: get_scheduler_metadata, flash_attn_with_kvcache, flash_attn_varlen_func |
| [python/sglang/srt/hardware_backend/sail/attention/flash_mla.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/flash_mla.py#L34-L58) | .py | doc: SAIL-specific FlashMLA ops. defines: get_mla_metadata, flash_mla_with_kvcache, flash_mla_sparse_fwd |
| [python/sglang/srt/hardware_backend/sail/attention/flashattention_backend.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/flashattention_backend.py#L19-L43) | .py | defines: SailFlashAttentionBackend, SailFlashAttentionMultiStepBackend |
| [python/sglang/srt/hardware_backend/sail/attention/flashmla_backend.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/flashmla_backend.py#L34-L58) | .py | defines: SailFlashMLABackend, SailFlashMLAMultiStepDraftBackend |
| [python/sglang/srt/hardware_backend/sail/attention/hybrid_attn_backend.py :L8-L12](../../../../OSS/sglang/python/sglang/srt/hardware_backend/sail/attention/hybrid_attn_backend.py#L8-L12) | .py | defines: SailHybridAttnBackend |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
