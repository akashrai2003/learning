# Tools / Migrations

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Developer/conversion/benchmark/diagnostic utilities in `tools/migrations`. Trace inputs, outputs and the engine component served by each utility.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tools/migrations/README.md:L1`](../../../../OSS/basalt/tools/migrations/README.md#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/migrations/README.md#L1) | Documentation: Migration. Compare the stated contract with implementation/configuration. |
| [`tools/migrations/basalt_v1_to_v2.py:L33`](../../../../OSS/basalt/tools/migrations/basalt_v1_to_v2.py#L33) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/migrations/basalt_v1_to_v2.py#L33) | Python tool/script with entry points `die` (L33), `new_meta` (L37), `migrate` (L52), `main` (L106). Trace callers, input validation and matching tests. |
| [`tools/migrations/config_v1_to_v2.py:L27`](../../../../OSS/basalt/tools/migrations/config_v1_to_v2.py#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/migrations/config_v1_to_v2.py#L27) | Python tool/script with entry points `name_of` (L27), `migrated` (L31) — The v2 object for a v1 one; ValueError when `old` is not a v1 config that names its model., `main` (L65). Trace callers, input validation and matching tests. |
| [`tools/migrations/test_basalt_v1_to_v2.py:L23`](../../../../OSS/basalt/tools/migrations/test_basalt_v1_to_v2.py#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/migrations/test_basalt_v1_to_v2.py#L23) | Regression test/support source with entry points `Migrate` (L23), `setUp` (L24), `tearDown` (L52), `test_migrate` (L55). Pair its setup/assertions with the production path. |
| [`tools/migrations/test_config_v1_to_v2.py:L22`](../../../../OSS/basalt/tools/migrations/test_config_v1_to_v2.py#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/migrations/test_config_v1_to_v2.py#L22) | Regression test/support source with entry points `Migration` (L22), `run_it` (L23), `test_the_shape` (L29), `test_names_are_normalized` (L37). Pair its setup/assertions with the production path. |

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

**Coverage ledger:** 5 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
