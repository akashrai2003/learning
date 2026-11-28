# Registered tests: cp

**Scope:** test/registered/cp · **Tracked files:** 6 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/cp/test_cp_strategy_unit.py :L56-L80](../../../../OSS/sglang/test/registered/cp/test_cp_strategy_unit.py#L56-L80) | .py | defines: _ExtendMode, _FakeCPGroup, _bcg_config, TestCPBCGConfiguration, TestCPStrategyUnit, TestPrefillCPBCGReplay, TestCPZigzagStrategy, TestCPInterleaveStrategy |
| [test/registered/cp/test_deepseek_v3_cp_single_node.py :L27-L51](../../../../OSS/sglang/test/registered/cp/test_deepseek_v3_cp_single_node.py#L27-L51) | .py | defines: TestDeepseekV3CPInSeqSplit |
| [test/registered/cp/test_deepseek_v4_flash_fp4_b200_cp.py :L36-L60](../../../../OSS/sglang/test/registered/cp/test_deepseek_v4_flash_fp4_b200_cp.py#L36-L60) | .py | doc: B200 extra CI: DeepSeek-V4-Flash FP4 with attn-CP. defines: TestDSV4FlashFP4B200Balanced_CP_Megamoe, TestDSV4FlashFP4B200_CP_DSpark |
| [test/registered/cp/test_dsa_prefill_cp.py :L23-L47](../../../../OSS/sglang/test/registered/cp/test_dsa_prefill_cp.py#L23-L47) | .py | defines: TestDSACPInterleave, TestDSACPInterleaveEP |
| [test/registered/cp/test_gpt_oss_4gpu_mxfp4_cp.py :L9-L32](../../../../OSS/sglang/test/registered/cp/test_gpt_oss_4gpu_mxfp4_cp.py#L9-L32) | .py | defines: TestGptOss4GpuMxfp4CP |
| [test/registered/cp/test_gqa_prefill_cp.py :L21-L45](../../../../OSS/sglang/test/registered/cp/test_gqa_prefill_cp.py#L21-L45) | .py | defines: TestGQACP2TP2EP2, TestGQACPTP2CP2EP4, TestGQACPCP4EP4 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
