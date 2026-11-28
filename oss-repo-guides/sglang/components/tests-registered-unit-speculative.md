# Registered tests: unit/speculative

**Scope:** test/registered/unit/speculative · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/speculative/test_dspark_engram_commit_in_graph.py :L23-L47](../../../../OSS/sglang/test/registered/unit/speculative/test_dspark_engram_commit_in_graph.py#L23-L47) | .py | doc: SGLANG_OPT_DSV41_POST_FORWARD_CUDA_GRAPH: the static verify epilogue records the defines: test_gated_kernel_skips_dead_rows_and_closed_gate, _commit_reference, _epilogue_for_accept, te… |
| [test/registered/unit/speculative/test_dspark_sampling_accept_graph.py :L34-L58](../../../../OSS/sglang/test/registered/unit/speculative/test_dspark_sampling_accept_graph.py#L34-L58) | .py | doc: SGLANG_OPT_DSV41_SAMPLING_ACCEPT_GRAPH: the captured sampling accept must equal the defines: _tp_sync, _sampling_info, _worker, _eligible, test_routes_only_all_sampled_static_steps, _g… |
| [test/registered/unit/speculative/test_pd_eagle_draft_proposal.py :L28-L52](../../../../OSS/sglang/test/registered/unit/speculative/test_pd_eagle_draft_proposal.py#L28-L52) | .py | doc: A PD decode's first EAGLE draft input carries a rejection-sampling proposal. defines: _spec, _batch, TestPdEagleDraftProposal |
| [test/registered/unit/speculative/test_pd_ngram_draft_input.py :L45-L69](../../../../OSS/sglang/test/registered/unit/speculative/test_pd_ngram_draft_input.py#L45-L69) | .py | doc: A PD decode batch under NGRAM speculation carries an NGRAM verify input. defines: _future_map, _prebuilt_batch, _running_input, TestPdNgramDraftInput, TestPdNgramPromptSeeding |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
