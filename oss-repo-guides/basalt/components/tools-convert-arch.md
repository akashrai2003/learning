# Tools / Convert / Arch

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Developer/conversion/benchmark/diagnostic utilities in `tools/convert/arch`. Trace inputs, outputs and the engine component served by each utility.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tools/convert/arch/__init__.py:L13`](../../../../OSS/basalt/tools/convert/arch/__init__.py#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/convert/arch/__init__.py#L13) | Python tool/script with entry points `gguf_stem` (L13) — The file name alone, with a trailing `.gguf` (any case) and a shard suffix `-<digits>-of-<digits>` (any case) , `Arch` (L19), `register` (L76), `for_architecture` (L81) — The rules for `general.architecture`; an architecture without its own entry is converted as Flash-Next.. Trace callers, input validation and matching tests. |
| [`tools/convert/arch/deepseek41.py:L70`](../../../../OSS/basalt/tools/convert/arch/deepseek41.py#L70) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/convert/arch/deepseek41.py#L70) | Python tool/script with entry points `engram_row_bytes` (L70) — Bytes of one Engram row of `type_id` holding `row_values` values; 0 for a type the rows cannot have, and for a, `DeepSeek41` (L79), `license` (L89), `default_name` (L95). Trace callers, input validation and matching tests. |
| [`tools/convert/arch/hy4flash.py:L34`](../../../../OSS/basalt/tools/convert/arch/hy4flash.py#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/convert/arch/hy4flash.py#L34) | Python tool/script with entry points `Hy4Flash` (L34), `mtp_layers` (L47), `license` (L52), `hf_meta` (L58) — License text and config.json from the Hugging Face directory; `sources` entries for them.. Trace callers, input validation and matching tests. |
| [`tools/convert/arch/qwen4exp.py:L35`](../../../../OSS/basalt/tools/convert/arch/qwen4exp.py#L35) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/convert/arch/qwen4exp.py#L35) | Python tool/script with entry points `Qwen4Exp` (L35), `native` (L42), `license` (L45) — The model's license, with its full text (the license requires it in every copy)., `default_name` (L52). Trace callers, input validation and matching tests. |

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
