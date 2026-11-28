# Repository Root Direct Files

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 12

## Responsibility and boundaries

Top-level metadata and entry files. Start with project scope, contribution rules and the build entry.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`.dockerignore:L1`](../../../../OSS/basalt/.dockerignore#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.dockerignore#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`.gitattributes:L1`](../../../../OSS/basalt/.gitattributes#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.gitattributes#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`.gitignore:L1`](../../../../OSS/basalt/.gitignore#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.gitignore#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`AGENTS.md:L3`](../../../../OSS/basalt/AGENTS.md#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/AGENTS.md#L3) | Documentation: AGENTS.md. Compare the stated contract with implementation/configuration. |
| [`CMakeLists.txt:L1`](../../../../OSS/basalt/CMakeLists.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/CMakeLists.txt#L1) | Build configuration: find the targets, model gates, flags and sources it selects. |
| [`CONTRIBUTING.md:L71`](../../../../OSS/basalt/CONTRIBUTING.md#L71) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/CONTRIBUTING.md#L71) | Documentation: Contributing to Basalt. Compare the stated contract with implementation/configuration. |
| [`Dockerfile:L1`](../../../../OSS/basalt/Dockerfile#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/Dockerfile#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`LICENSE:L6`](../../../../OSS/basalt/LICENSE#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/LICENSE#L6) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`README.md:L4`](../../../../OSS/basalt/README.md#L4) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/README.md#L4) | Documentation: Requirements. Compare the stated contract with implementation/configuration. |
| [`THIRD_PARTY_LICENSES:L12`](../../../../OSS/basalt/THIRD_PARTY_LICENSES#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/THIRD_PARTY_LICENSES#L12) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`requirements-test.txt:L1`](../../../../OSS/basalt/requirements-test.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/requirements-test.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`requirements.txt:L1`](../../../../OSS/basalt/requirements.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/requirements.txt#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |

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

**Coverage ledger:** 12 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
