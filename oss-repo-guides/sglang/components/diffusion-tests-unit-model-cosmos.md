# Diffusion tests: unit/model-cosmos

**Scope:** python/sglang/multimodal_gen/test/unit/model-cosmos · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_cosmos3.py :L99-L123](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos3.py#L99-L123) | .py | doc: Unit tests for Cosmos3 config, weight mapping, and sampling params. defines: _apply, _cosmos3_server_args, _RopeOnlyTransformer, TestCosmos3RopePlacement, TestCosmos3T1FusedQKNormRoPE,… |
| [python/sglang/multimodal_gen/test/unit/test_cosmos3_cfg_parallel.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos3_cfg_parallel.py#L27-L51) | .py | defines: _Transformer, _Scheduler, _make_stage, _tokens, _make_batch, _denoise, _worker, test_two_rank_cfg_parallel_matches_single_gpu_bf16 |
| [python/sglang/multimodal_gen/test/unit/test_cosmos3_multiview.py :L226-L250](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos3_multiview.py#L226-L250) | .py | doc: Unit tests for the Cosmos3 Multiview-AV port: visibility predicate against defines: _adjust_multiview, _transformer_config, _fa4_available, _pair_predicate, _tiny_metadata, _token_role… |
| [python/sglang/multimodal_gen/test/unit/test_cosmos3_rollout.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos3_rollout.py#L34-L58) | .py | doc: Unit tests for the Cosmos3 RL rollout path: rollout scheduler grid defines: _serving_scheduler, _rollout_batch, _prepare, TestPrepareRolloutRequestScheduler, TestCosmos3ServingStep, _F… |
| [python/sglang/multimodal_gen/test/unit/test_cosmos3_sim_auto.py :L121-L145](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos3_sim_auto.py#L121-L145) | .py | doc: Unit tests for the Cosmos3-Nano-Sim-Auto port: artifact validation, the defines: _artifact, _transformer_config, TestManifest, TestSchedule, _grid, _items, _schedule, TestLayout … |
| [python/sglang/multimodal_gen/test/unit/test_cosmos3_step_mixed_precision.py :L45-L69](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos3_step_mixed_precision.py#L45-L69) | .py | doc: Unit tests for step-based W8A8/W8A16 mixed precision on ModelOpt FP8. defines: _quant_config_with_policy, _make_loaded_fp8_linear, TestCheckpointPolicyParsing, TestPolicyResolution, Te… |
| [python/sglang/multimodal_gen/test/unit/test_cosmos_dreams.py :L196-L220](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos_dreams.py#L196-L220) | .py | doc: Unit tests for the Cosmos-Dreams port: artifact validation, causal frame defines: _artifact, _two_embodiment_artifact, TestCosmosDreamsManifest, TestCosmosDreamsActions, TestCosmosDrea… |
| [python/sglang/multimodal_gen/test/unit/test_cosmos_dreams_frustum.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos_dreams_frustum.py#L27-L51) | .py | doc: Unit tests for Cosmos-Dreams frustum K/V retrieval: selector geometry, defines: _pose, _selector, TestFrustumSelector, _encode_chunk_anchored, TestPoseRecovery, TestResolveFrustumSelec… |
| [python/sglang/multimodal_gen/test/unit/test_cosmos_dreams_realtime.py :L59-L83](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos_dreams_realtime.py#L59-L83) | .py | doc: Cosmos-Dreams realtime (tick) session: adapter, action control, and tick helpers. defines: TestActionControl, TestTickHelpers, TestRegistration, TestAdapter |
| [python/sglang/multimodal_gen/test/unit/test_cosmos_dreams_transfer.py :L105-L129](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cosmos_dreams_transfer.py#L105-L129) | .py | doc: Unit tests for the Cosmos-Dreams-Transfer port: control-video contract defines: _artifact, _FakeTokenizer, TestCosmosDreamsTransferHistory, TestTransferManifest, TestTransferFramesAndH… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
