# Diffusion tests: unit/disagg

**Scope:** python/sglang/multimodal_gen/test/unit/disagg · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_disagg_extra_tensors.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_disagg_extra_tensors.py#L32-L56) | .py | defines: test_flux3_encoding_survives_each_transfer_hop, test_task_type_survives_disagg_transfer, test_qwen21_disagg_encoder_loads_condition_vae, test_qwen21_conditioning_survives_disagg_tr… |
| [python/sglang/multimodal_gen/test/unit/test_disagg_orchestration.py :L50-L74](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_disagg_orchestration.py#L50-L74) | .py | doc: Exercise the real head's transfer protocol with lightweight worker peers. defines: test_pipeline_transfer_and_slot_reuse |
| [python/sglang/multimodal_gen/test/unit/test_disagg_request_serialization.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_disagg_request_serialization.py#L29-L53) | .py | doc: The diffusion head accepts its data contract, not arbitrary Python globals. defines: _sampling_classes, test_model_request_roundtrip, _NestedParams, _PluginSamplingParams, test_server_… |
| [python/sglang/multimodal_gen/test/unit/test_disagg_roles.py :L73-L97](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_disagg_roles.py#L73-L97) | .py | doc: Unit tests for disaggregation role-based module filtering. defines: TestFlux3RoleLoading, _GlobalStageArgsMixin, TestRoleType, TestGetModuleRole, TestFilterModulesForRole, TestFilterMo… |
| [python/sglang/multimodal_gen/test/unit/test_disagg_trace.py :L50-L74](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_disagg_trace.py#L50-L74) | .py | doc: Unit tests for OTel trace-context propagation across the diffusion disagg defines: _enable_minimal_otel, _srt_trace_server_args, _traceparent_from, _roundtrip_scalar_fields, TestDisagg… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
