# Serve / Web

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 10

## Responsibility and boundaries

Python server subsystem in `serve/web`. Trace request parsing, service/model state, engine protocol, stream/cancel behavior and API errors.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`serve/web/app.css:L50`](../../../../OSS/basalt/serve/web/app.css#L50) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/app.css#L50) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/app.js:L45`](../../../../OSS/basalt/serve/web/app.js#L45) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/app.js#L45) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/apple-touch-icon.png`](../../../../OSS/basalt/serve/web/apple-touch-icon.png) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/apple-touch-icon.png) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/favicon-32.png`](../../../../OSS/basalt/serve/web/favicon-32.png) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/favicon-32.png) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/favicon.svg:L1`](../../../../OSS/basalt/serve/web/favicon.svg#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/favicon.svg#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/index.html:L1`](../../../../OSS/basalt/serve/web/index.html#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/index.html#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/logs.js:L4`](../../../../OSS/basalt/serve/web/logs.js#L4) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/logs.js#L4) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/mark.svg:L1`](../../../../OSS/basalt/serve/web/mark.svg#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/mark.svg#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/monitor.html:L1`](../../../../OSS/basalt/serve/web/monitor.html#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/monitor.html#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`serve/web/monitor.js:L23`](../../../../OSS/basalt/serve/web/monitor.js#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/web/monitor.js#L23) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |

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
