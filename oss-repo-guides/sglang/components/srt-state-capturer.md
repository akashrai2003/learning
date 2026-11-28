# SRT state capturer

**Scope:** python/sglang/srt/state_capturer · **Tracked files:** 4 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/state_capturer/__init__.py](../../../../OSS/sglang/python/sglang/srt/state_capturer/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/state_capturer/base.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/state_capturer/base.py#L25-L49) | .py | defines: get_tensor_size_bytes, BaseDeviceCache, BaseHostCache, TopkCaptureOutput, BaseTopkCapturer |
| [python/sglang/srt/state_capturer/indexer_topk.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/state_capturer/indexer_topk.py#L20-L44) | .py | defines: IndexerTopkCapturer, get_global_indexer_capturer, set_global_indexer_capturer, destroy_global_indexer_capturer, maybe_capture_indexer_topk, extract_indexer_topk_from_meta_info, cre… |
| [python/sglang/srt/state_capturer/routed_experts.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/state_capturer/routed_experts.py#L36-L60) | .py | defines: _is_scattered_a2a_backend, RoutedExpertsCapturer, merge_pipeline_stage_rows, merge_relayed_routed_experts, returned_routed_experts_output, get_global_experts_capturer, set_global_e… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
