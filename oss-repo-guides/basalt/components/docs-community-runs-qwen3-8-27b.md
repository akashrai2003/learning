# Docs / Community / Runs / Qwen3.8 27B

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 6

## Responsibility and boundaries

Documentation/evidence under `docs/community/runs/qwen3.8-27b`. Read the stated contract with its implementation, build configuration, or measurement setup.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/community/runs/qwen3.8-27b/0e1013ee644c.json:L1`](../../../../OSS/basalt/docs/community/runs/qwen3.8-27b/0e1013ee644c.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/qwen3.8-27b/0e1013ee644c.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/qwen3.8-27b/3aef50e183cc.json:L1`](../../../../OSS/basalt/docs/community/runs/qwen3.8-27b/3aef50e183cc.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/qwen3.8-27b/3aef50e183cc.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/qwen3.8-27b/90e8d990ad04.json:L1`](../../../../OSS/basalt/docs/community/runs/qwen3.8-27b/90e8d990ad04.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/qwen3.8-27b/90e8d990ad04.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/qwen3.8-27b/9855077e4bac.json:L1`](../../../../OSS/basalt/docs/community/runs/qwen3.8-27b/9855077e4bac.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/qwen3.8-27b/9855077e4bac.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/qwen3.8-27b/bae46cf53542.json:L1`](../../../../OSS/basalt/docs/community/runs/qwen3.8-27b/bae46cf53542.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/qwen3.8-27b/bae46cf53542.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |
| [`docs/community/runs/qwen3.8-27b/e34cf252a72d.json:L1`](../../../../OSS/basalt/docs/community/runs/qwen3.8-27b/e34cf252a72d.json#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community/runs/qwen3.8-27b/e34cf252a72d.json#L1) | One submitted benchmark record; read its schema and environment alongside the benchmark protocol. It is evidence, not implementation code. |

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

**Coverage ledger:** 6 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
