# Data / Bench / Deepseek41

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Workloads, profiles or fixtures in `data/bench/deepseek41`. Treat these as experiment inputs and trace the consuming parser.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`data/bench/deepseek41/conv.ids:L1`](../../../../OSS/basalt/data/bench/deepseek41/conv.ids#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/bench/deepseek41/conv.ids#L1) | Fixed token-ID workload used by a benchmark or quality path; identify the parser, model and intended measurement. |
| [`data/bench/deepseek41/prefill.ids:L1`](../../../../OSS/basalt/data/bench/deepseek41/prefill.ids#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/bench/deepseek41/prefill.ids#L1) | Fixed token-ID workload used by a benchmark or quality path; identify the parser, model and intended measurement. |
| [`data/bench/deepseek41/prose.ids:L1`](../../../../OSS/basalt/data/bench/deepseek41/prose.ids#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/bench/deepseek41/prose.ids#L1) | Fixed token-ID workload used by a benchmark or quality path; identify the parser, model and intended measurement. |
| [`data/bench/deepseek41/struct.ids:L1`](../../../../OSS/basalt/data/bench/deepseek41/struct.ids#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/bench/deepseek41/struct.ids#L1) | Fixed token-ID workload used by a benchmark or quality path; identify the parser, model and intended measurement. |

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

**Coverage ledger:** 4 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
