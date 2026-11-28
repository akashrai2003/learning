# Diffusion package: csrc

**Scope:** python/sglang/multimodal_gen/csrc · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion support, examples, benchmarks and package metadata support separate pipeline workflows; follow their concrete entrypoint and consumer.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/csrc/attn/vmoba_attn/vmoba/__init__.py :L1-L8](../../../../OSS/sglang/python/sglang/multimodal_gen/csrc/attn/vmoba_attn/vmoba/__init__.py#L1-L8) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/csrc/attn/vmoba_attn/vmoba/vmoba.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/csrc/attn/vmoba_attn/vmoba/vmoba.py#L30-L54) | .py | defines: calc_chunks, _select_threshold_query_head, _select_threshold_block, _select_threshold_overall, _select_threshold_head_global, MixedAttention, moba_attn_varlen, process_moba_input … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
