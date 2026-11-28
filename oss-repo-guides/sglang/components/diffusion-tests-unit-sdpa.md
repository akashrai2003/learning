# Diffusion tests: unit/sdpa

**Scope:** python/sglang/multimodal_gen/test/unit/sdpa · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_dynamic_cudnn_sdpa_routing.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_dynamic_cudnn_sdpa_routing.py#L24-L48) | .py | defines: _qkv, TestDynamicCudnnSDPARouting, _impl, TestDynamicCudnnSelection, _IntoOnLongSegments, TestVarlenSegmentsWriteInPlace |
| [python/sglang/multimodal_gen/test/unit/test_sdpa_cudnn_priority.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sdpa_cudnn_priority.py#L32-L56) | .py | doc: ``allow_cudnn_sdp`` has to override torch's own backend choice. defines: _qkv, _kernel_under, _impl, test_allow_cudnn_sdp_beats_the_backend_torch_would_pick, test_opting_out_leaves_bac… |
| [python/sglang/multimodal_gen/test/unit/test_sdpa_sharded_heads.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sdpa_sharded_heads.py#L28-L52) | .py | doc: Heads sharded by TP or Ulysses must reproduce the unsharded torch SDPA. defines: _impl, _qkv, _request, TestSDPAShardedHeads |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
