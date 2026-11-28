# Docs / Community / Runs / Inkling 2 Mini

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 11

## Responsibility and boundaries

Documentation/evidence under `docs/community/runs/inkling-2-mini`. Read the stated contract with its implementation, build configuration, or measurement setup.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/community/runs/inkling-2-mini/28766f22c5e6.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/28766f22c5e6.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/28766f22c5e6.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/317f313a5eab.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/317f313a5eab.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/317f313a5eab.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/45561eb33c90.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/45561eb33c90.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/45561eb33c90.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/48f0bea00e49.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/48f0bea00e49.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/48f0bea00e49.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/a71c4a807263.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/a71c4a807263.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/a71c4a807263.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/a72058d4010d.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/a72058d4010d.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/a72058d4010d.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/affc61fac96e.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/affc61fac96e.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/affc61fac96e.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/bb0ef8128691.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/bb0ef8128691.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/bb0ef8128691.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/dd604a3b0845.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/dd604a3b0845.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/dd604a3b0845.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/e5959e648ab3.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/e5959e648ab3.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/e5959e648ab3.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/inkling-2-mini/f2ce22756f33.json:L1`](../../../../OSS/basalt/docs/community/runs/inkling-2-mini/f2ce22756f33.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/inkling-2-mini/f2ce22756f33.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |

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

**Coverage ledger:** 11 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
