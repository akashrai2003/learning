# Src / Program / Cli

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 12

## Responsibility and boundaries

Related repository files under `src/program/cli`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/program/cli/arguments.cpp:L15`](../../../../OSS/basalt/src/program/cli/arguments.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/arguments.cpp#L15) | CLI/program implementation with entry points `basalt::program::cli` (L15), `parse_options` (L16), `args` (L144). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/arguments.hpp:L6`](../../../../OSS/basalt/src/program/cli/arguments.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/arguments.hpp#L6) | CLI/program implementation with entry points `basalt::program` (L6), `basalt::model` (L7), `basalt::program::cli` (L9), `parse_options` (L12). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/gpu.cpp:L15`](../../../../OSS/basalt/src/program/cli/gpu.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/gpu.cpp#L15) | CLI/program implementation with entry points `basalt::program::cli` (L15), `select_gpus` (L17), `bp` (L18). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/gpu.hpp:L7`](../../../../OSS/basalt/src/program/cli/gpu.hpp#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/gpu.hpp#L7) | CLI/program implementation with entry points `basalt::model` (L7), `basalt::program` (L8), `basalt::program::cli` (L10), `select_gpus` (L15). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/help.cpp:L6`](../../../../OSS/basalt/src/program/cli/help.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/help.cpp#L6) | CLI/program implementation with entry points `basalt::program::cli` (L6), `usage` (L8). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/help.hpp:L3`](../../../../OSS/basalt/src/program/cli/help.hpp#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/help.hpp#L3) | CLI/program implementation with entry points `basalt::program::cli` (L3), `usage` (L5). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/serve.cpp:L12`](../../../../OSS/basalt/src/program/cli/serve.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/serve.cpp#L12) | CLI/program implementation with entry points `basalt::program::cli` (L12), `serve_subcommand` (L17). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/serve.hpp:L3`](../../../../OSS/basalt/src/program/cli/serve.hpp#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/serve.hpp#L3) | CLI/program implementation with entry points `basalt::program::cli` (L3), `serve_subcommand` (L5). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/startup.cpp:L19`](../../../../OSS/basalt/src/program/cli/startup.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/startup.cpp#L19) | CLI/program implementation with entry points `basalt::program::cli` (L19), `find_model` (L24), `pack_tokens` (L53), `start` (L90). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/startup.hpp:L8`](../../../../OSS/basalt/src/program/cli/startup.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/startup.hpp#L8) | CLI/program implementation with entry points `basalt::program` (L8), `basalt::model` (L9), `basalt::program::cli` (L11), `start` (L14). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/tokens.cpp:L10`](../../../../OSS/basalt/src/program/cli/tokens.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/tokens.cpp#L10) | CLI/program implementation with entry points `basalt::program::cli` (L10), `parse_i64_list` (L12), `text` (L14), `input` (L16). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/cli/tokens.hpp:L9`](../../../../OSS/basalt/src/program/cli/tokens.hpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/cli/tokens.hpp#L9) | CLI/program implementation with entry points `basalt::program::cli` (L9), `parse_i64_list` (L11), `load_tokens_file` (L12), `load_spec_oracle` (L13). Trace parsing, refusal/error paths and model hand-off. |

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
