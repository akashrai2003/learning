# Docs / Changelog

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 14

## Responsibility and boundaries

Documentation/evidence under `docs/changelog`. Read the stated contract with its implementation, build configuration, or measurement setup.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/changelog/0.1.0.md:L1`](../../../../OSS/basalt/docs/changelog/0.1.0.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.1.0.md#L1) | Documentation: 0.1.0. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.2.0.md:L1`](../../../../OSS/basalt/docs/changelog/0.2.0.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.2.0.md#L1) | Documentation: 0.2.0. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.2.1.md:L1`](../../../../OSS/basalt/docs/changelog/0.2.1.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.2.1.md#L1) | Documentation: 0.2.1. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.3.0.md:L27`](../../../../OSS/basalt/docs/changelog/0.3.0.md#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.3.0.md#L27) | Documentation: 0.3.0. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.3.1.md:L36`](../../../../OSS/basalt/docs/changelog/0.3.1.md#L36) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.3.1.md#L36) | Documentation: 0.3.1. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.3.2.md:L17`](../../../../OSS/basalt/docs/changelog/0.3.2.md#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.3.2.md#L17) | Documentation: 0.3.2. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.3.3.md:L1`](../../../../OSS/basalt/docs/changelog/0.3.3.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.3.3.md#L1) | Documentation: 0.3.3. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.4.0.md:L1`](../../../../OSS/basalt/docs/changelog/0.4.0.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.4.0.md#L1) | Documentation: 0.4.0. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.4.1.md:L1`](../../../../OSS/basalt/docs/changelog/0.4.1.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.4.1.md#L1) | Documentation: 0.4.1. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.5.0.md:L1`](../../../../OSS/basalt/docs/changelog/0.5.0.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.5.0.md#L1) | Documentation: 0.5.0. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.5.5.md:L1`](../../../../OSS/basalt/docs/changelog/0.5.5.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.5.5.md#L1) | Documentation: 0.5.5. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.5.6.md:L76`](../../../../OSS/basalt/docs/changelog/0.5.6.md#L76) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.5.6.md#L76) | Documentation: 0.5.6. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/0.5.7.md:L29`](../../../../OSS/basalt/docs/changelog/0.5.7.md#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/0.5.7.md#L29) | Documentation: 0.5.7. Compare the stated contract with implementation/configuration. |
| [`docs/changelog/index.md:L1`](../../../../OSS/basalt/docs/changelog/index.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/changelog/index.md#L1) | Documentation: Changelog. Compare the stated contract with implementation/configuration. |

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

**Coverage ledger:** 14 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
