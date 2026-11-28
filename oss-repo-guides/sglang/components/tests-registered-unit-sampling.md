# Registered tests: unit/sampling

**Scope:** test/registered/unit/sampling · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/sampling/test_ascend_sampler.py :L21-L45](../../../../OSS/sglang/test/registered/unit/sampling/test_ascend_sampler.py#L21-L45) | .py | doc: CPU-only tests for Ascend sampling dispatch and mask export contracts. defines: TestAscendSamplerDispatch, TestAscendSamplingMaskCapture |
| [test/registered/unit/sampling/test_custom_logit_processor.py :L40-L64](../../../../OSS/sglang/test/registered/unit/sampling/test_custom_logit_processor.py#L40-L64) | .py | doc: Unit tests for srt/sampling/custom_logit_processor.py — no server, no model loading. defines: _make_req, TestApplyCustomLogitProcessor, _WriteRowId, TestCustomLogitProcessorRows, TestC… |
| [test/registered/unit/sampling/test_penalty_status_pool.py :L20-L44](../../../../OSS/sglang/test/registered/unit/sampling/test_penalty_status_pool.py#L20-L44) | .py | defines: _req, _pool, _admit, _expected_penalties, _stacked, TestMinNewTokens, TestHistory, TestParams … |
| [test/registered/unit/sampling/test_renorm_policy.py :L21-L45](../../../../OSS/sglang/test/registered/unit/sampling/test_renorm_policy.py#L21-L45) | .py | doc: Which renorm variant runs, from the published config alone. defines: TestRenormPolicy |
| [test/registered/unit/sampling/test_sampling_batch_info.py :L38-L62](../../../../OSS/sglang/test/registered/unit/sampling/test_sampling_batch_info.py#L38-L62) | .py | doc: Unit tests for srt/sampling/sampling_batch_info.py — no server, no model loading. defines: _tables_step, _make_info, _serial_batched_fill, _grammar, TestSamplingPipelineOrder, TestBuil… |
| [test/registered/unit/sampling/test_sampling_metadata_staging.py :L29-L53](../../../../OSS/sglang/test/registered/unit/sampling/test_sampling_metadata_staging.py#L29-L53) | .py | doc: Sampling metadata built on the host and copied to the device in one transfer. defines: _req, _H2DCopies, _admitted_pool, _step_penalties, _SamplingMetadataTestBase, TestSamplingMetadat… |
| [test/registered/unit/sampling/test_sampling_params.py :L35-L59](../../../../OSS/sglang/test/registered/unit/sampling/test_sampling_params.py#L35-L59) | .py | doc: Unit tests for srt/sampling/sampling_params.py — no server, no model loading. defines: TestSamplingParamsInit, TestSamplingParamsVerify, TestSamplingParamsNormalize, TestSamplingParams… |
| [test/registered/unit/sampling/test_sampling_params_pool.py :L24-L48](../../../../OSS/sglang/test/registered/unit/sampling/test_sampling_params_pool.py#L24-L48) | .py | defines: _req, _gather, _exec, _PoolTestCase, TestSamplerParams, TestSeeds, TestPenaltyIndices, TestSlotLifecycle … |
| [test/registered/unit/sampling/test_synthid.py :L28-L52](../../../../OSS/sglang/test/registered/unit/sampling/test_synthid.py#L28-L52) | .py | defines: _pool, _drop_below_half_of_max, _reference_law, TestSynthIDAlgorithm, TestSynthIDStatePool, TestSynthIDWatermark |
| [test/registered/unit/sampling/test_synthid_adapter.py :L30-L54](../../../../OSS/sglang/test/registered/unit/sampling/test_synthid_adapter.py#L30-L54) | .py | defines: _resolve, _features, _request, _info, _watermarks, _top_k_top_p, _rows, TestSynthIDConfig … |
| [test/registered/unit/sampling/test_torch_sampling_top_k_bound.py :L19-L43](../../../../OSS/sglang/test/registered/unit/sampling/test_torch_sampling_top_k_bound.py#L19-L43) | .py | doc: The bounded top-k sort in the torch sampler must match the full vocabulary sort. defines: _probs, _run, TestTorchSamplingTopKBound |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
