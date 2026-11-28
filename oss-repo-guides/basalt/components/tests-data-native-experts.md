# Tests / Data / Native Experts

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 6

## Responsibility and boundaries

Regression tests/fixtures in `tests/data/native_experts`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/data/native_experts/coder-iq1_m.txt:L1`](../../../../OSS/basalt/tests/data/native_experts/coder-iq1_m.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/data/native_experts/coder-iq1_m.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`tests/data/native_experts/iq2_xs.txt:L1`](../../../../OSS/basalt/tests/data/native_experts/iq2_xs.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/data/native_experts/iq2_xs.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`tests/data/native_experts/iq3_s.txt:L1`](../../../../OSS/basalt/tests/data/native_experts/iq3_s.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/data/native_experts/iq3_s.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`tests/data/native_experts/iq3_xxs.txt:L1`](../../../../OSS/basalt/tests/data/native_experts/iq3_xxs.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/data/native_experts/iq3_xxs.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`tests/data/native_experts/q2_0.txt:L1`](../../../../OSS/basalt/tests/data/native_experts/q2_0.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/data/native_experts/q2_0.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`tests/data/native_experts/swift-iq2_xs.txt:L1`](../../../../OSS/basalt/tests/data/native_experts/swift-iq2_xs.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/data/native_experts/swift-iq2_xs.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |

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
