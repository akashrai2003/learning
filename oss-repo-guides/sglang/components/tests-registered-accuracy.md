# Registered tests: accuracy

**Scope:** test/registered/accuracy · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/accuracy/models/test_npu_qwen36_block_fp8_gsm8k.py :L100-L124](../../../../OSS/sglang/test/registered/accuracy/models/test_npu_qwen36_block_fp8_gsm8k.py#L100-L124) | .py | doc: Qwen3.6 native block-FP8 or MXFP8 TP2 + NEXTN accuracy on Ascend 950DT. defines: TestNpuQwen36BlockFp8Gsm8k |
| [test/registered/accuracy/models/test_text_models_gsm8k_eval.py :L43-L67](../../../../OSS/sglang/test/registered/accuracy/models/test_text_models_gsm8k_eval.py#L43-L67) | .py | defines: TestNightlyGsm8KEval |
| [test/registered/accuracy/models/test_vlms_mmmu_eval.py :L54-L78](../../../../OSS/sglang/test/registered/accuracy/models/test_vlms_mmmu_eval.py#L54-L78) | .py | defines: TestNightlyVLMMmmuEval |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
