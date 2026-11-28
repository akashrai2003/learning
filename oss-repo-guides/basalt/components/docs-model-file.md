# Docs / Model File

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Documentation/evidence under `docs/model-file`. Read the stated contract with its implementation, build configuration, or measurement setup.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/model-file/deepseek.md:L20`](../../../../OSS/basalt/docs/model-file/deepseek.md#L20) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/deepseek.md#L20) | Documentation: DeepSeek packs. Compare the stated contract with implementation/configuration. |
| [`docs/model-file/ernie55.md:L3`](../../../../OSS/basalt/docs/model-file/ernie55.md#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/ernie55.md#L3) | Documentation: ERNIE-5.5-Flash pack. Compare the stated contract with implementation/configuration. |
| [`docs/model-file/gemma4.md:L38`](../../../../OSS/basalt/docs/model-file/gemma4.md#L38) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/gemma4.md#L38) | Documentation: Gemma 4 pack. Compare the stated contract with implementation/configuration. |
| [`docs/model-file/hy4-flash.md:L5`](../../../../OSS/basalt/docs/model-file/hy4-flash.md#L5) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/hy4-flash.md#L5) | Documentation: Hy4-flash packs. Compare the stated contract with implementation/configuration. |
| [`docs/model-file/inkling2.md:L3`](../../../../OSS/basalt/docs/model-file/inkling2.md#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/inkling2.md#L3) | Documentation: Inkling 2 Mini pack. Compare the stated contract with implementation/configuration. |
| [`docs/model-file/qwen38-27b.md:L27`](../../../../OSS/basalt/docs/model-file/qwen38-27b.md#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/qwen38-27b.md#L27) | Documentation: Qwen3.8-27B pack. Compare the stated contract with implementation/configuration. |
| [`docs/model-file/qwen38-flash-next.md:L28`](../../../../OSS/basalt/docs/model-file/qwen38-flash-next.md#L28) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file/qwen38-flash-next.md#L28) | Documentation: Flash-Next packs. Compare the stated contract with implementation/configuration. |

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
