# Backend Model Integration Tests

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 2

## Responsibility and boundaries

Backend Model Integration Tests groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`tests/test_llama_cpp.py:L51-L71`](../../../../OSS/GenieX/tests/test_llama_cpp.py#L51-L71) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`tests/test_llama_cpp.py:L51-L71`](../../../../OSS/GenieX/tests/test_llama_cpp.py#L51-L71) | Declarations: def test_model_manager_pull (L53); def test_model_manager_pull_mtp (L59); def _run_multi_turn (L64); def _chat_prompt (L86); def test_llm_prefix_cache (L100); def test_llm_prefix_cache_fallback (L144); … 21 more |
| [`tests/test_qairt.py:L37-L57`](../../../../OSS/GenieX/tests/test_qairt.py#L37-L57) | Declarations: def test_model_manager_pull (L39); def _run_multi_turn (L44); def _quality_misses (L66); def test_llm_generate (L87); def test_llm_greedy_is_deterministic (L104); def _vlm_prompt (L142); … 3 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 23: Evaluation, regression testing and sustained application behavior](../../../originals/edge-inference-roadmap/weeks/week-23.md)

### Combined weekly plans
- [Week 31: Edge lifecycle, sustained load and optional accelerator survey](../../../weeks/week-31.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
- [Week 37: Regression suite and reproducible release](../../../weeks/week-37.md)
