# Registered tests: unit/api/v1

**Scope:** test/registered/unit/api/v1 · **Tracked files:** 2 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/api/v1/test_json_contract.py :L43-L67](../../../../OSS/sglang/test/registered/unit/api/v1/test_json_contract.py#L43-L67) | .py | doc: JSON-contract tests for the generated Python API types (sglang.api.v1). defines: compact, sp, TestSamplingParams, TestGenerateRequest, TestCarriers, TestFinishReason, TestFrames |
| [test/registered/unit/api/v1/test_parity.py :L104-L128](../../../../OSS/sglang/test/registered/unit/api/v1/test_parity.py#L104-L128) | .py | doc: Parity of the `/generate` and HiCache API vocabularies: the hand-written Python defines: compact, load_fixtures, codec, TestCrossLanguageFixtures, TestHiCacheRequestParity, TestRequest… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
