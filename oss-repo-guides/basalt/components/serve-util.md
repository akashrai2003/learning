# Serve / Util

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 8

## Responsibility and boundaries

Python server subsystem in `serve/util`. Trace request parsing, service/model state, engine protocol, stream/cancel behavior and API errors.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`serve/util/__init__.py:L1`](../../../../OSS/basalt/serve/util/__init__.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/__init__.py#L1) | Python server implementation. Trace callers, input validation and matching tests. |
| [`serve/util/console.py:L10`](../../../../OSS/basalt/serve/util/console.py#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/console.py#L10) | Python server implementation with entry points `tagged` (L10) — A startup line: the label padded to a column, then the text.. Trace callers, input validation and matching tests. |
| [`serve/util/logbuf.py:L19`](../../../../OSS/basalt/serve/util/logbuf.py#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/logbuf.py#L19) | Python server implementation with entry points `LogBuffer` (L19) — A thread-safe ring of the last CAPACITY lines with rising ids., `TeeStream` (L66) — Wraps sys.stdout/stderr: passes everything through and adds each complete line to the buffer as `src`., `ColorStream` (L88) — Wraps a terminal stream: error lines are red and warning lines yellow, by the markers of serve/util/loglevel.p, `tail_file` (L141) — Follow a file from its end, adding complete lines to the buffer; wa… |
| [`serve/util/loglevel.py:L29`](../../../../OSS/basalt/serve/util/loglevel.py#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/loglevel.py#L29) | Python server implementation with entry points `unstamp` (L29) — The line without the time the server put before it in engine.log; a line without one comes back as it is., `EngineLine` (L35), `engine_line` (L41) — The parts of an engine log line, or None when the line is not one., `server_level` (L53) — The level a `[server] ` line states, or None when the line is not a server line.. Trace callers, input validation and matching tests. |
| [`serve/util/telemetry.py:L25`](../../../../OSS/basalt/serve/util/telemetry.py#L25) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/telemetry.py#L25) | Python server implementation with entry points `_load_nvml` (L25) — Load and initialize the NVML shared library once per process; None when unavailable., `_Nvml` (L61), `gpu_reader` (L191) — The card's readings, from NVML., `_cpu_name` (L197). Trace callers, input validation and matching tests. |
| [`serve/util/text.py:L10`](../../../../OSS/basalt/serve/util/text.py#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/text.py#L10) | Python server implementation with entry points `ByteTokenizer` (L10) — Tiny stand-in tokenizer for tests without the pack: one id per UTF-8 byte, specials as ids >= 256., `control_literals` (L42) — The tokenizer's control tokens: the special literals it reads as tokens only when asked to parse them., `Detokenizer` (L51) — Constant-time incremental decode: token bytes go through an incremental UTF-8 decoder that holds a split, `stop_strings` (L79) — The request's stop strin… |
| [`serve/util/ui_state.py:L7`](../../../../OSS/basalt/serve/util/ui_state.py#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/ui_state.py#L7) | Python server implementation with entry points `UIState` (L7), `stream_state` (L67), `__init__` (L8), `start` (L17). Trace callers, input validation and matching tests. |
| [`serve/util/vram.py:L10`](../../../../OSS/basalt/serve/util/vram.py#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/util/vram.py#L10) | Python server implementation with entry points `_ProcInfo` (L10), `_command` (L15) — The first words of a process's command line, else its pid alone., `processes` (L28) — (pid, bytes of memory or None when NVML cannot read it) of the compute processes on GPU `index`; [] when NVML, `gpu_count` (L47) — The GPUs NVML has, by trying indices (the reader has no count call of its own).. Trace callers, input validation and matching tests. |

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
