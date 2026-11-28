# .Github / Workflows

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Related repository files under `.github/workflows`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`.github/workflows/ci.yml:L201`](../../../../OSS/basalt/.github/workflows/ci.yml#L201) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/ci.yml#L201) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/community-review.yml:L1`](../../../../OSS/basalt/.github/workflows/community-review.yml#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/community-review.yml#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/community-sync.yml:L1`](../../../../OSS/basalt/.github/workflows/community-sync.yml#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/community-sync.yml#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/community.yml:L1`](../../../../OSS/basalt/.github/workflows/community.yml#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/community.yml#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/pr-labels.yml:L41`](../../../../OSS/basalt/.github/workflows/pr-labels.yml#L41) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/pr-labels.yml#L41) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/release-discord.yml:L1`](../../../../OSS/basalt/.github/workflows/release-discord.yml#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/release-discord.yml#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/release.yml:L1`](../../../../OSS/basalt/.github/workflows/release.yml#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/release.yml#L1) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/review.yml:L113`](../../../../OSS/basalt/.github/workflows/review.yml#L113) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/review.yml#L113) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |
| [`.github/workflows/ui-screenshot.yml:L58`](../../../../OSS/basalt/.github/workflows/ui-screenshot.yml#L58) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/.github/workflows/ui-screenshot.yml#L58) | Structured configuration, fixture or profile. Identify its schema, validator/defaults and runtime consumer. |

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

**Coverage ledger:** 9 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
