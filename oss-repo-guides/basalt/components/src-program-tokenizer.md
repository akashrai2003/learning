# Src / Program / Tokenizer

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Related repository files under `src/program/tokenizer`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/program/tokenizer/bpe.cpp:L14`](../../../../OSS/basalt/src/program/tokenizer/bpe.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/tokenizer/bpe.cpp#L14) | CLI/program implementation with entry points `basalt::program` (L14), `ByteAlphabet` (L23), `unspell` (L37), `hash_bytes` (L49). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/tokenizer/pretok_qwen35.cpp:L11`](../../../../OSS/basalt/src/program/tokenizer/pretok_qwen35.cpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/tokenizer/pretok_qwen35.cpp#L11) | CLI/program implementation with entry points `basalt::program::tokenizer` (L11), `Cp` (L37), `read_cp` (L43), `ascii_lower` (L52). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/tokenizer/unicode_flags.cpp:L12`](../../../../OSS/basalt/src/program/tokenizer/unicode_flags.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/tokenizer/unicode_flags.cpp#L12) | CLI/program implementation with entry points `basalt::program::tokenizer` (L12), `is_white_space` (L400), `build_table` (L405), `t` (L406). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/tokenizer/unicode_flags.hpp:L8`](../../../../OSS/basalt/src/program/tokenizer/unicode_flags.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/tokenizer/unicode_flags.hpp#L8) | CLI/program implementation with entry points `basalt::program::tokenizer` (L8), `CptFlag` (L10), `decode_cp` (L18), `cpt_flag_table` (L40). Trace parsing, refusal/error paths and model hand-off. |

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

**Coverage ledger:** 4 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
