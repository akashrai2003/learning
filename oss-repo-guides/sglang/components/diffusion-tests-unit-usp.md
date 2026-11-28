# Diffusion tests: unit/usp

**Scope:** python/sglang/multimodal_gen/test/unit/usp · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_usp_all_valid_key_mask.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_all_valid_key_mask.py#L24-L48) | .py | doc: An all-valid key mask must not force the dense-mask SDPA path. defines: _CountingSdpa, _sdpa, TestAllValidKeyMask |
| [python/sglang/multimodal_gen/test/unit/test_usp_ipc_a2a_guard.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_ipc_a2a_guard.py#L18-L42) | .py | doc: `_ipc_input_a2a_qkv` must decline cross-attention shapes. defines: TestIpcInputA2AQkvGuard, TestIpcSkippedUnderCompile |
| [python/sglang/multimodal_gen/test/unit/test_usp_packed_qkv_a2a.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_packed_qkv_a2a.py#L24-L48) | .py | doc: The packed Ulysses Q/K/V input exchange must be bit-identical to the defines: TestA2AStagingBuffer, TestPackedQKVInputA2A, TestPackedQKVRowViewPredicate |
| [python/sglang/multimodal_gen/test/unit/test_usp_ring_replicated.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_ring_replicated.py#L16-L40) | .py | doc: Replicated-token paths under ring parallelism: dispatch, merge, KV order. defines: _sdpa, _LseImpl, _ring_pair_via_impl, RingReplicatedBase, TestRingReplicatedPrefix, TestRingReplicate… |
| [python/sglang/multimodal_gen/test/unit/test_usp_ring_tail_pad.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_usp_ring_tail_pad.py#L16-L40) | .py | doc: Ring + tail-pad dispatch: a2a within Ulysses, ring clamped to pad_start. defines: TestRingTailPadDispatch |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
