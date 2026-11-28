# Data / Profiles

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Workloads, profiles or fixtures in `data/profiles`. Treat these as experiment inputs and trace the consuming parser.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`data/profiles/deepseek41-40x384-dspark.prof`](../../../../OSS/basalt/data/profiles/deepseek41-40x384-dspark.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/deepseek41-40x384-dspark.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |
| [`data/profiles/deepseek41-40x384.prof`](../../../../OSS/basalt/data/profiles/deepseek41-40x384.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/deepseek41-40x384.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |
| [`data/profiles/ernie55-43x512.prof`](../../../../OSS/basalt/data/profiles/ernie55-43x512.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/ernie55-43x512.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |
| [`data/profiles/gemma4-30x128.prof`](../../../../OSS/basalt/data/profiles/gemma4-30x128.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/gemma4-30x128.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |
| [`data/profiles/hy4flash-42x512.prof`](../../../../OSS/basalt/data/profiles/hy4flash-42x512.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/hy4flash-42x512.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |
| [`data/profiles/inkling2-24x128.prof`](../../../../OSS/basalt/data/profiles/inkling2-24x128.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/inkling2-24x128.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |
| [`data/profiles/qwen4exp-48x512.prof`](../../../../OSS/basalt/data/profiles/qwen4exp-48x512.prof) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/data/profiles/qwen4exp-48x512.prof) | Profile/input artifact consumed by model or benchmark code; trace its parser and intended hardware/model geometry. |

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

**Coverage ledger:** 7 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
