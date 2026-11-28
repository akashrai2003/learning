# Tools / Quality Suite

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 10

## Responsibility and boundaries

Developer/conversion/benchmark/diagnostic utilities in `tools/quality_suite`. Trace inputs, outputs and the engine component served by each utility.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tools/quality_suite/analysis.py:L1`](../../../../OSS/basalt/tools/quality_suite/analysis.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/analysis.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/basalt_score.py:L1`](../../../../OSS/basalt/tools/quality_suite/basalt_score.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/basalt_score.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/common.py:L8`](../../../../OSS/basalt/tools/quality_suite/common.py#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/common.py#L8) | Python tool/script with entry points `special_ids` (L8), `token_roles` (L13) — Role per token. Assistant span: after "</turn> model \n" (and an optional "</channel>...<channel/>", `smoke_convs` (L58) — --smoke: a fixed deterministic slice of the corpus, every `stride`-th conversation shorter than max_len tokens. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/extract.py:L1`](../../../../OSS/basalt/tools/quality_suite/extract.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/extract.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/gen.py:L1`](../../../../OSS/basalt/tools/quality_suite/gen.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/gen.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/llama_project.cpp:L22`](../../../../OSS/basalt/tools/quality_suite/llama_project.cpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/llama_project.cpp#L22) | Developer/conversion/benchmark/diagnostic utility with entry points `Row` (L22), `Seq` (L23), `rd` (L24), `Ctx` (L26). Identify its inputs and generated/observed outputs. |
| [`tools/quality_suite/make_req.py:L1`](../../../../OSS/basalt/tools/quality_suite/make_req.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/make_req.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/score.py:L1`](../../../../OSS/basalt/tools/quality_suite/score.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/score.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/slim_ref.py:L1`](../../../../OSS/basalt/tools/quality_suite/slim_ref.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/slim_ref.py#L1) | Python tool/script. Trace callers, input validation and matching tests. |
| [`tools/quality_suite/test_score.py:L24`](../../../../OSS/basalt/tools/quality_suite/test_score.py#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/quality_suite/test_score.py#L24) | Regression test/support source with entry points `write_reference` (L24), `write_test_bin` (L37) — llama_project's output: per row k float log-probs, the leftover, the argmax (int32)., `kld` (L46), `ScorerTest` (L51). Pair its setup/assertions with the production path. |

## Study path

1. Write the input/output and state/resource this component owns.
2. Trace one representative call through the next owner; include failures, cancellation, buffer lifetime and async completion.
3. Pair implementation with the nearest tests/fixtures and build target. For CUDA, record the reference, model geometry, parity result and benchmark required by the contributor guide.
4. Return to the [repository traversal](../README.md) and connect this component to model load, prompt/prefill, decode, sampling and response.

## Questions to answer

- Which invariants does this component promise to its caller?
- Who owns each buffer, model state, stream, cache entry or protocol message before and after the call?
- What happens for unsupported geometry/device, missing memory, malformed input, cancellation or partial failure?
- Which regression check protects the contract, and which end-to-end quality/performance check would be needed for a numerical or speed change?

**Coverage ledger:** 10 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
