# Hardware backend: mlu

**Scope:** python/sglang/srt/hardware_backend/mlu · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Platform adapters implement shared worker, attention, memory, and kernel contracts. Trace capability detection through backend selection and a device-specific test.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hardware_backend/mlu/attention/metadata.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlu/attention/metadata.py#L15-L39) | .py | doc: Shared forward metadata for MLU attention backends. defines: ForwardMetadata, build_forward_metadata, build_forward_metadata, build_forward_metadata |
| [python/sglang/srt/hardware_backend/mlu/attention/mha_backend.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlu/attention/mha_backend.py#L27-L51) | .py | doc: BF16 paged MHA and GQA attention for Cambricon MLUs. defines: MLUMHABackend |
| [python/sglang/srt/hardware_backend/mlu/attention/mla_backend.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlu/attention/mla_backend.py#L25-L49) | .py | doc: Eager BF16 MLA with dense MHA one-shot and chunked-prefix prefill. defines: MLAForwardMetadata, MLUMhaChunkKVRunner, MLUMLABackend |
| [python/sglang/srt/hardware_backend/mlu/attention/utils.py :L13-L24](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlu/attention/utils.py#L13-L24) | .py | doc: Shared validation for MLU attention backends. defines: validate_attention |
| [python/sglang/srt/hardware_backend/mlu/memory_pool.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/hardware_backend/mlu/memory_pool.py#L25-L49) | .py | doc: Paged HND KV storage for Cambricon attention kernels. defines: MLUMHATokenToKVPool, MLUMLATokenToKVPool |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
