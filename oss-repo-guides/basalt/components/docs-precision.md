# Docs / Precision

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 10

## Responsibility and boundaries

Documentation/evidence under `docs/precision`. Read the stated contract with its implementation, build configuration, or measurement setup.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/precision/deepseek41.md:L31`](../../../../OSS/basalt/docs/precision/deepseek41.md#L31) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/deepseek41.md#L31) | Documentation: DeepSeek-V4.1-Flash precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/ernie55.md:L57`](../../../../OSS/basalt/docs/precision/ernie55.md#L57) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/ernie55.md#L57) | Documentation: ERNIE-5.5-Flash precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/gemma4.md:L73`](../../../../OSS/basalt/docs/precision/gemma4.md#L73) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/gemma4.md#L73) | Documentation: Gemma 4 precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/hy4-flash.md:L13`](../../../../OSS/basalt/docs/precision/hy4-flash.md#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/hy4-flash.md#L13) | Documentation: Hy4-flash precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/index.md:L1`](../../../../OSS/basalt/docs/precision/index.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/index.md#L1) | Documentation: Precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/inkling2.md:L19`](../../../../OSS/basalt/docs/precision/inkling2.md#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/inkling2.md#L19) | Documentation: Inkling 2 Mini precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/quality-suite.md:L37`](../../../../OSS/basalt/docs/precision/quality-suite.md#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/quality-suite.md#L37) | Documentation: Quality suite. Compare the stated contract with implementation/configuration. |
| [`docs/precision/quality.md:L22`](../../../../OSS/basalt/docs/precision/quality.md#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/quality.md#L22) | Documentation: How quality is measured. Compare the stated contract with implementation/configuration. |
| [`docs/precision/qwen38-27b.md:L20`](../../../../OSS/basalt/docs/precision/qwen38-27b.md#L20) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/qwen38-27b.md#L20) | Documentation: Qwen3.8-27B precision. Compare the stated contract with implementation/configuration. |
| [`docs/precision/qwen38-flash-next.md:L12`](../../../../OSS/basalt/docs/precision/qwen38-flash-next.md#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/precision/qwen38-flash-next.md#L12) | Documentation: Qwen3.8-Flash-Next precision. Compare the stated contract with implementation/configuration. |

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
