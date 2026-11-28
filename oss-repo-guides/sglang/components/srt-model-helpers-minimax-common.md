# Model helpers: minimax common

**Scope:** python/sglang/srt/models/minimax_common · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Shared model-family helpers; read each helper with its importers, checkpoint conventions, and architecture tests.

## How the files collaborate

Model adapters are selected from model configuration/registry, load checkpoint-specific names and tensor layouts, then compose shared layers and return logits/features through ModelRunner. Pick one architecture and follow config → weight mapping → forward → attention/cache → output head; compare neighboring model tests for the contract that is shared.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/models/minimax_common/__init__.py](../../../../OSS/sglang/python/sglang/srt/models/minimax_common/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/minimax_common/amd/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/models/minimax_common/amd/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/minimax_common/amd/minimax_m3_hip.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/models/minimax_common/amd/minimax_m3_hip.py#L39-L63) | .py | doc: ROCm glue of minimax_m3: the branches the model takes under _is_hip, bound there as _hip. defines: init_attention, sparse_qk_index_norm_rope_cache, sparse_attn_kwargs, moe_cls, norm_qu… |
| [python/sglang/srt/models/minimax_common/amd/minimax_m3_hip_moe.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/models/minimax_common/amd/minimax_m3_hip_moe.py#L19-L43) | .py | doc: The gfx950 MoE layer of minimax_m3: folds the shared expert into the aiter MoE output. defines: MiniMaxM3MoEGfx950 |
| [python/sglang/srt/models/minimax_common/minimax_weight_loader.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/models/minimax_common/minimax_weight_loader.py#L10-L34) | .py | doc: MiniMax-M3 checkpoint names and layouts of the Quark and llm-compressor exports, shared by defines: mxfp8_linear_scale_alias, remap_llm_compressor_nvfp4_expert |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
