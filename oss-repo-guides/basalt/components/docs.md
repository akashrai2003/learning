# Docs

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 8

## Responsibility and boundaries

Related repository files under `docs`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`docs/arm64.md:L32`](../../../../OSS/basalt/docs/arm64.md#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/arm64.md#L32) | Documentation: Arm64 and the integrated Blackwell GPU. Compare the stated contract with implementation/configuration. |
| [`docs/basalt-file-changelog.md:L17`](../../../../OSS/basalt/docs/basalt-file-changelog.md#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/basalt-file-changelog.md#L17) | Documentation: `.basalt` file format changelog. Compare the stated contract with implementation/configuration. |
| [`docs/building.md:L1`](../../../../OSS/basalt/docs/building.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/building.md#L1) | Documentation: Building and testing. Compare the stated contract with implementation/configuration. |
| [`docs/community.md:L30`](../../../../OSS/basalt/docs/community.md#L30) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/community.md#L30) | Documentation: Community runs. Compare the stated contract with implementation/configuration. |
| [`docs/model-file.md:L1`](../../../../OSS/basalt/docs/model-file.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/model-file.md#L1) | Documentation: `.basalt` model file. Compare the stated contract with implementation/configuration. |
| [`docs/platforms.md:L3`](../../../../OSS/basalt/docs/platforms.md#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/platforms.md#L3) | Documentation: Platforms. Compare the stated contract with implementation/configuration. |
| [`docs/probe.md:L1`](../../../../OSS/basalt/docs/probe.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/probe.md#L1) | Documentation: basalt-probe. Compare the stated contract with implementation/configuration. |
| [`docs/running.md:L16`](../../../../OSS/basalt/docs/running.md#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/docs/running.md#L16) | Documentation: Running the server. Compare the stated contract with implementation/configuration. |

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
