# Registered tests: backends

**Scope:** test/registered/backends · **Tracked files:** 5 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/backends/test_deepseek_v3_fp4_cutedsl_moe.py :L27-L51](../../../../OSS/sglang/test/registered/backends/test_deepseek_v3_fp4_cutedsl_moe.py#L27-L51) | .py | doc: CuteDSL MoE e2e with EP=TP=4 (moe_a2a=none): each GPU holds 1/4 of the defines: TestDeepseekV3FP4CuteDSLMoEEP4 |
| [test/registered/backends/test_flashinfer_fusion_preflight.py :L19-L43](../../../../OSS/sglang/test/registered/backends/test_flashinfer_fusion_preflight.py#L19-L43) | .py | doc: Distributed tests for FlashInfer allreduce-fusion workspace preflight. defines: _get_free_port, _run_rank, _spawn_and_collect, TestFlashInferPreflightDistributed |
| [test/registered/backends/test_flashinfer_nvfp4_online_moe_backend.py :L20-L44](../../../../OSS/sglang/test/registered/backends/test_flashinfer_nvfp4_online_moe_backend.py#L20-L44) | .py | defines: FlashinferNvFp4OnlineMoeBackendBase, TestFlashinferTrtllmGenMoeBackendNvFp4Online, TestFlashinferCuteDSLMoeBackendNvFp4Online, TestFlashinferCuteDSLMoeBackendNvFp4OnlineW4A16, Test… |
| [test/registered/backends/test_flashinfer_trtllm_gen_moe_backend.py :L19-L43](../../../../OSS/sglang/test/registered/backends/test_flashinfer_trtllm_gen_moe_backend.py#L19-L43) | .py | defines: FlashinferTrtllmGenMoeBackendFP8Base, FlashinferTrtllmGenMoeBackendBF16Base, FlashinferTrtllmGenMoeBackendMXFP8Base, FlashinferTrtllmGenMoeBackendMXFP8A2ABase, FlashinferTrtllmGenM… |
| [test/registered/backends/test_torch_compile.py :L22-L46](../../../../OSS/sglang/test/registered/backends/test_torch_compile.py#L22-L46) | .py | defines: TestTorchCompile |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
