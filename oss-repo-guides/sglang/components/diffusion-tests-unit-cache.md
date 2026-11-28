# Diffusion tests: unit/cache

**Scope:** python/sglang/multimodal_gen/test/unit/cache · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_cache_dit_integration.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cache_dit_integration.py#L11-L35) | .py | defines: _FakeDBCacheConfig, _FakeForwardPattern, _FakeTaylorSeerCalibratorConfig, _install_cache_dit_stub, _install_sglang_dependency_stubs, _install_torch_stub, _import_module_with_stub, … |
| [python/sglang/multimodal_gen/test/unit/test_cache_dit_per_request.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_cache_dit_per_request.py#L27-L51) | .py | doc: Per-request Cache-DiT: request-param validation and the mount/refresh/ defines: TestIdeogramActiveCacheRefresh, TestResolveCacheDitRequestOverrides, _batch, TestPerRequestCacheDitTrans… |
| [python/sglang/multimodal_gen/test/unit/test_conditioning_cache.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_conditioning_cache.py#L33-L57) | .py | defines: Encoder, VAE, VisionLanguageEncoder, test_changed_instruction_reuses_vision_but_not_joint_embedding, test_content_masks_model_identity_and_copy_isolation, test_h3_reference_rows_ar… |
| [python/sglang/multimodal_gen/test/unit/test_denoising_cache_reset.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_denoising_cache_reset.py#L27-L51) | .py | doc: DenoisingStage resets every DiT's cache state at the start of a request. defines: _Expert, TestDenoisingCacheReset |
| [python/sglang/multimodal_gen/test/unit/test_idle_cache_release.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_idle_cache_release.py#L19-L43) | .py | defines: _Clock, worker, _finish_request, test_cache_is_released_only_after_the_scheduler_idles, test_without_an_idle_hook_each_request_still_releases, test_idle_scheduler_wait_policy |
| [python/sglang/multimodal_gen/test/unit/test_teacache_lifecycle.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_teacache_lifecycle.py#L17-L41) | .py | doc: Regression tests for request and CFG branch isolation in TeaCache. defines: TestTeaCache |
| [python/sglang/multimodal_gen/test/unit/test_text_encoding_cache.py :L77-L101](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_text_encoding_cache.py#L77-L101) | .py | defines: FullHiddenStateEncoder, LibraryEncoder, make_text_config, test_cache_stores_only_consumed_text_conditioning, test_encode_text_applies_per_call_tokenizer_overrides, DummyTextEncodin… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
