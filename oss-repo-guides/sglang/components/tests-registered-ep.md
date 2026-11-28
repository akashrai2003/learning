# Registered tests: ep

**Scope:** test/registered/ep · **Tracked files:** 9 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/ep/test_deepep_large.py :L23-L47](../../../../OSS/sglang/test/registered/ep/test_deepep_large.py#L23-L47) | .py | defines: TestDeepseekMTP, TestDeepseekV32TBO |
| [test/registered/ep/test_deepep_small.py :L21-L45](../../../../OSS/sglang/test/registered/ep/test_deepep_small.py#L21-L45) | .py | defines: TestPureDP, TestTP, TestTBO, TestMTPWithTBO |
| [test/registered/ep/test_deepep_small_extra.py :L18-L42](../../../../OSS/sglang/test/registered/ep/test_deepep_small_extra.py#L18-L42) | .py | defines: TestHybridDPTP, TestTBOWithTPAttn, TestTBOWithTPAttnAndDenseDP |
| [test/registered/ep/test_eplb_no_a2a.py :L34-L58](../../../../OSS/sglang/test/registered/ep/test_eplb_no_a2a.py#L34-L58) | .py | doc: EPLB with redundant experts on the no-a2a MoE path (--moe-a2a-backend none). defines: TestEPLBNoA2A, TestEPLBNoA2ADPAttention |
| [test/registered/ep/test_flashinfer_a2a.py :L20-L44](../../../../OSS/sglang/test/registered/ep/test_flashinfer_a2a.py#L20-L44) | .py | defines: TestFlashinferA2ATrtllmRoutedFP4, TestFlashinferA2ATrtllmRoutedFP8 |
| [test/registered/ep/test_flashinfer_dispatcher.py :L39-L63](../../../../OSS/sglang/test/registered/ep/test_flashinfer_dispatcher.py#L39-L63) | .py | doc: FlashinferDispatcher over FlashInfer's NVLink one-sided all-to-all on 4 GPUs. defines: TestFlashinferDispatcher |
| [test/registered/ep/test_mooncake_ep_small.py :L30-L54](../../../../OSS/sglang/test/registered/ep/test_mooncake_ep_small.py#L30-L54) | .py | defines: TestTP, TestPureDP |
| [test/registered/ep/test_routed_experts_dp_readback.py :L38-L62](../../../../OSS/sglang/test/registered/ep/test_routed_experts_dp_readback.py#L38-L62) | .py | doc: DP>1 routed-expert readback parity for DeepEP-family A2A backends. defines: _deep_ep_has, _deep_ep_nccl_compatible, _ReadbackMixin, TestRoutedExpertsReadbackDeepEP, TestRoutedExpertsRe… |
| [test/registered/ep/test_tbo_shared_experts_fusion.py :L19-L43](../../../../OSS/sglang/test/registered/ep/test_tbo_shared_experts_fusion.py#L19-L43) | .py | defines: TestTBOWithSharedExpertsFusion |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
