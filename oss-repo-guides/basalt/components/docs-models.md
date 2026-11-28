# Docs / Models

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 8

## Responsibility and boundaries

Documentation/evidence under `docs/models`. Read the stated contract with its implementation, build configuration, or measurement setup.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/models/deepseek41.md:L12`](../../../../OSS/basalt/docs/models/deepseek41.md#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/deepseek41.md#L12) | Documentation: DeepSeek-V4.1-Flash. Compare the stated contract with implementation/configuration. |
| [`docs/models/ernie55.md:L1`](../../../../OSS/basalt/docs/models/ernie55.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/ernie55.md#L1) | Documentation: ERNIE-5.5-Flash. Compare the stated contract with implementation/configuration. |
| [`docs/models/gemma4.md:L59`](../../../../OSS/basalt/docs/models/gemma4.md#L59) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/gemma4.md#L59) | Documentation: Gemma 4. Compare the stated contract with implementation/configuration. |
| [`docs/models/hy4-flash.md:L40`](../../../../OSS/basalt/docs/models/hy4-flash.md#L40) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/hy4-flash.md#L40) | Documentation: Hy4-flash. Compare the stated contract with implementation/configuration. |
| [`docs/models/index.md:L1`](../../../../OSS/basalt/docs/models/index.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/index.md#L1) | Documentation: Models. Compare the stated contract with implementation/configuration. |
| [`docs/models/inkling2.md:L51`](../../../../OSS/basalt/docs/models/inkling2.md#L51) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/inkling2.md#L51) | Documentation: Inkling 2 Mini. Compare the stated contract with implementation/configuration. |
| [`docs/models/qwen38-27b.md:L9`](../../../../OSS/basalt/docs/models/qwen38-27b.md#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/qwen38-27b.md#L9) | Documentation: Qwen3.8-27B. Compare the stated contract with implementation/configuration. |
| [`docs/models/qwen38-flash-next.md:L11`](../../../../OSS/basalt/docs/models/qwen38-flash-next.md#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/models/qwen38-flash-next.md#L11) | Documentation: Qwen3.8-Flash-Next. Compare the stated contract with implementation/configuration. |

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

**Coverage ledger:** 8 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
