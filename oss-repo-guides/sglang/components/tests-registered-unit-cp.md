# Registered tests: unit/cp

**Scope:** test/registered/unit/cp · **Tracked files:** 2 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/cp/test_qsa_cp_paged_prefill.py :L23-L47](../../../../OSS/sglang/test/registered/unit/cp/test_qsa_cp_paged_prefill.py#L23-L47) | .py | doc: Exercise QSA CP cached-prefix attention with the CUDA paged kernel. defines: test_qsa_cp_paged_prefix_matches_full_context |
| [test/registered/unit/cp/test_qsa_cp_unit.py :L34-L58](../../../../OSS/sglang/test/registered/unit/cp/test_qsa_cp_unit.py#L34-L58) | .py | doc: CPU checks for QSA's zigzag-only context parallel entrypoints. defines: test_qsa_cp_rejects_unsupported_strategy_before_metadata_or_collectives, test_qsa_model_forward_prefetches_exact… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
