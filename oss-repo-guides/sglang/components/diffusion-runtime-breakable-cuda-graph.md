# Diffusion runtime: breakable cuda graph

**Scope:** python/sglang/multimodal_gen/runtime/breakable_cuda_graph · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/__init__.py#L1-L1) | .py | doc: Diffusion breakable CUDA graph runtime helpers. |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/prompt_padding.py :L71-L95](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/prompt_padding.py#L71-L95) | .py | doc: Utilities for breakable CUDA graph (BCG) prompt padding. defines: first_tensor, select_text_bucket, pad_tensor_dim, pad_nested_dim, prompt_seq_and_dim, pad_nested_text_dim, bucket_text… |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/replay_token.py :L21-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/replay_token.py#L21-L31) | .py | doc: Replay-token tracking for diffusion BCG replays. defines: get_current_replay_token, replay_token_scope |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/runner.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/runner.py#L56-L80) | .py | doc: Breakable CUDA graph (BCG) runner for diffusion DiT transformers. defines: _env_int, _map_tensors, _flatten_tensors, _flatten_kwargs, _signature_leaf, _signature_kwargs, _signature_sum… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
