# Diffusion tests: unit/scheduler

**Scope:** python/sglang/multimodal_gen/test/unit/scheduler · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_scheduler_client.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_scheduler_client.py#L42-L66) | .py | defines: test_session_release_reaches_owner_over_zmq, test_scheduler_isolates_invalid_messages_and_replies, test_server_warmup_reaches_every_replica_without_skewing_round_robin, test_sync_s… |
| [python/sglang/multimodal_gen/test/unit/test_scheduler_rollout_unit.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_scheduler_rollout_unit.py#L52-L76) | .py | doc: Unit tests for FlowRolloutController, whose ``transition`` the rollout passes defines: _make_rollout_controller, TestRolloutControllerOwnership, TestSchedulerRolloutOdeUnit, _flowgrpo_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
