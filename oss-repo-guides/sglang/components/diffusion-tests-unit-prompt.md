# Diffusion tests: unit/prompt

**Scope:** python/sglang/multimodal_gen/test/unit/prompt · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_prompt_enhancement.py :L66-L90](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_prompt_enhancement.py#L66-L90) | .py | defines: completion, test_config_rejects_invalid_or_conflicting_fields, test_missing_auth_env_fails_at_startup, test_disabled_path_does_not_need_a_client, test_upstream_failures_are_not_sil… |
| [python/sglang/multimodal_gen/test/unit/test_resolve_prompts.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_resolve_prompts.py#L9-L33) | .py | defines: _make_generator, TestResolvePrompts |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
