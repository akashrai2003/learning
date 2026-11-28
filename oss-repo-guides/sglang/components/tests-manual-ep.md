# Manual tests: ep

**Scope:** test/manual/ep · **Tracked files:** 14 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/ep/test_deepep_internode.py :L25-L49](../../../../OSS/sglang/test/manual/ep/test_deepep_internode.py#L25-L49) | .py | defines: test_main, test_loop |
| [test/manual/ep/test_deepep_intranode.py :L23-L47](../../../../OSS/sglang/test/manual/ep/test_deepep_intranode.py#L23-L47) | .py | defines: test_main, test_loop |
| [test/manual/ep/test_deepep_low_latency.py :L20-L44](../../../../OSS/sglang/test/manual/ep/test_deepep_low_latency.py#L20-L44) | .py | defines: test_main, test_loop |
| [test/manual/ep/test_deepep_v2_deterministic.py :L24-L48](../../../../OSS/sglang/test/manual/ep/test_deepep_v2_deterministic.py#L24-L48) | .py | doc: Check exact logprobs across batches against a running DeepEP v2 server. defines: check_batch_invariance |
| [test/manual/ep/test_elastic_recover.py :L52-L76](../../../../OSS/sglang/test/manual/ep/test_elastic_recover.py#L52-L76) | .py | doc: Manual single-host Elastic EP recovery test. defines: _visible_device_ids, _server_args, TestElasticRecover4To4 |
| [test/manual/ep/test_elastic_scale.py :L46-L70](../../../../OSS/sglang/test/manual/ep/test_elastic_scale.py#L46-L70) | .py | doc: Manual tests for elastic EP scale-up. defines: _extra_server_args, _assert_generate_logprob_ok, _count_visible_gpus, _visible_device_ids, _scale_up_common_args, _ElasticScaleUpEndToEnd… |
| [test/manual/ep/test_eplb.py :L21-L45](../../../../OSS/sglang/test/manual/ep/test_eplb.py#L21-L45) | .py | defines: get_a2a_backend_config, get_a2a_backend_args, get_a2a_backend_kwargs, _BaseTestDynamicEPLB, TestDynamicEPLBSimple, TestDynamicEPLBMultiChunk, TestStaticEPLB |
| [test/manual/ep/test_eplb_mori.py :L18-L42](../../../../OSS/sglang/test/manual/ep/test_eplb_mori.py#L18-L42) | .py | defines: wait_all_ports_release, TestEPLBMoriStat, TestEPLBMoriStatApprox, TestEPLBMoriMultiChunk |
| [test/manual/ep/test_moe_deepep.py :L17-L41](../../../../OSS/sglang/test/manual/ep/test_moe_deepep.py#L17-L41) | .py | defines: TestPureTP, TestDPAttn |
| [test/manual/ep/test_moe_deepep_eval_accuracy_large.py :L15-L39](../../../../OSS/sglang/test/manual/ep/test_moe_deepep_eval_accuracy_large.py#L15-L39) | .py | defines: TestMoEDeepEPEvalAccuracyLarge |
| [test/manual/ep/test_mooncake_expert_backup.py :L20-L44](../../../../OSS/sglang/test/manual/ep/test_mooncake_expert_backup.py#L20-L44) | .py | defines: TestBackup |
| [test/manual/ep/test_moriep_combine_dtype.py :L12-L28](../../../../OSS/sglang/test/manual/ep/test_moriep_combine_dtype.py#L12-L28) | .py | doc: Lightweight (no-GPU) wiring guards for the MoRI blockwise-FP4 combine dtype. defines: TestMoriCombineDtypeFp4 |
| [test/manual/ep/test_nixl_ep.py :L55-L79](../../../../OSS/sglang/test/manual/ep/test_nixl_ep.py#L55-L79) | .py | defines: _EPTestBase, TestNixlEPTP, TestNixlEPDPAttn, TestNixlEPElasticEP, TestNixlMoeMooncakeElasticEP |
| [test/manual/ep/test_pplx_small.py :L18-L42](../../../../OSS/sglang/test/manual/ep/test_pplx_small.py#L18-L42) | .py | defines: TestPureDP, TestHybridDPTP |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
