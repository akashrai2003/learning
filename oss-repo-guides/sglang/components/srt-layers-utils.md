# SRT layers: utils

**Scope:** python/sglang/srt/layers/utils · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/utils/__init__.py :L1-L2](../../../../OSS/sglang/python/sglang/srt/layers/utils/__init__.py#L1-L2) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/utils/common.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/utils/common.py#L13-L37) | .py | defines: get_layer_id, pad_or_narrow_weight, is_strict_contiguous, strict_contiguous, copy_or_rebind_param, alias_or_bind_derived_param, PPMissingLayer, set_weight_attrs … |
| [python/sglang/srt/layers/utils/cp_utils.py :L8-L25](../../../../OSS/sglang/python/sglang/srt/layers/utils/cp_utils.py#L8-L25) | .py | doc: Import-only shims for deprecated NPU/MUSA backends awaiting CP refactoring. defines: _deprecated_platform_cp, cp_all_gather_rerange_output, cp_all_gather_rerange_kv_cache, cp_allgather… |
| [python/sglang/srt/layers/utils/layer_list.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/utils/layer_list.py#L27-L51) | .py | doc: Build a model's per-layer module list, sliced to this pipeline stage. defines: LayerFn, make_layers, make_pp_layers, _no_stage_facts |
| [python/sglang/srt/layers/utils/multi_platform.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/utils/multi_platform.py#L21-L45) | .py | doc: Deprecated compatibility shim for the former ``MultiPlatformOp``. defines: MultiPlatformOp |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
