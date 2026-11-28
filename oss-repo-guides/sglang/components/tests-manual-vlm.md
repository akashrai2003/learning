# Manual tests: vlm

**Scope:** test/manual/vlm · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/vlm/test_anthropic_vision.py :L26-L50](../../../../OSS/sglang/test/manual/vlm/test_anthropic_vision.py#L26-L50) | .py | doc: Tests for Anthropic-compatible image input via the /v1/messages endpoint. defines: _fetch_image_base64, TestAnthropicVision |
| [test/manual/vlm/test_mm_utils.py :L15-L39](../../../../OSS/sglang/test/manual/vlm/test_mm_utils.py#L15-L39) | .py | defines: _make_proxy_with_reconstruct_result, TestMultimodalInputsFromDict |
| [test/manual/vlm/verify_k25_equivalence.py :L22-L46](../../../../OSS/sglang/test/manual/vlm/verify_k25_equivalence.py#L22-L46) | .py | doc: Prove the two GPU-only rewrites in the K2.5 port are equivalent to main. defines: reference_preprocess, check_patchify, check_padded_value_is_not_zero, reference_rope, check_rope |
| [test/manual/vlm/verify_single_image_gather.py :L13-L37](../../../../OSS/sglang/test/manual/vlm/verify_single_image_gather.py#L13-L37) | .py | doc: Verify the single-image broadcast fast path vs the pad-to-max all_gather: defines: main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
