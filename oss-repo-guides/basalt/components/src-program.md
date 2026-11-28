# Src / Program

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 15

## Responsibility and boundaries

Related repository files under `src/program`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/program/auto_plan.cpp:L9`](../../../../OSS/basalt/src/program/auto_plan.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/auto_plan.cpp#L9) | CLI/program implementation with entry points `basalt::program` (L9), `fits` (L14), `auto_affinity_name` (L19), `auto_pool_workers` (L23). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/bench_main.cpp:L67`](../../../../OSS/basalt/src/program/bench_main.cpp#L67) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/bench_main.cpp#L67) | CLI/program implementation with entry points `fs` (L67), `engine_default` (L76), `fixtures_default` (L77), `fmt` (L79). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/community_row.cpp:L13`](../../../../OSS/basalt/src/program/community_row.cpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/community_row.cpp#L13) | CLI/program implementation with entry points `basalt::program` (L13), `json_quote` (L15), `num` (L40), `cpu_label` (L47). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/engine_session.cpp:L24`](../../../../OSS/basalt/src/program/engine_session.cpp#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/engine_session.cpp#L24) | CLI/program implementation with entry points `basalt::program` (L24), `secs` (L28), `LogFollower` (L31), `stop` (L37). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/generate.cpp:L11`](../../../../OSS/basalt/src/program/generate.cpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/generate.cpp#L11) | CLI/program implementation with entry points `main` (L11), `basalt::program::generate::run` (L12). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/gpu_select.cpp:L16`](../../../../OSS/basalt/src/program/gpu_select.cpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/gpu_select.cpp#L16) | CLI/program implementation with entry points `basalt::program` (L16), `trim` (L20), `split_commas` (L27), `all_digits` (L39). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/host_rates.cpp:L18`](../../../../OSS/basalt/src/program/host_rates.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/host_rates.cpp#L18) | CLI/program implementation with entry points `basalt::program` (L18), `measure_ram_read_gbps` (L26), `normalize_bus_id` (L71), `parse_link_rates` (L78). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/image_loan.cpp:L6`](../../../../OSS/basalt/src/program/image_loan.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/image_loan.cpp#L6) | CLI/program implementation with entry points `basalt::program` (L6), `image_lend_floor` (L8), `kv_giveback_order` (L19), `Spare` (L20). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/load_summary.cpp:L10`](../../../../OSS/basalt/src/program/load_summary.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/load_summary.cpp#L10) | CLI/program implementation with entry points `basalt::program` (L10), `number` (L16), `secs` (L21), `pct` (L22). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/probe_derive.cpp:L9`](../../../../OSS/basalt/src/program/probe_derive.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/probe_derive.cpp#L9) | CLI/program implementation with entry points `basalt::program` (L9), `fmt` (L12), `pick_workers` (L22), `balance_share` (L39). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/probe_main.cpp:L33`](../../../../OSS/basalt/src/program/probe_main.cpp#L33) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/probe_main.cpp#L33) | CLI/program implementation with entry points `fs` (L33), `Fixture` (L43), `engine_default` (L50), `fixtures_default` (L51). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/probe_rates.cpp:L24`](../../../../OSS/basalt/src/program/probe_rates.cpp#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/probe_rates.cpp#L24) | CLI/program implementation with entry points `basalt::program` (L24), `C` (L27), `median` (L28), `Event` (L34). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/probe_report.cpp:L12`](../../../../OSS/basalt/src/program/probe_report.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/probe_report.cpp#L12) | CLI/program implementation with entry points `basalt::program` (L12), `fmt` (L18), `s` (L25), `kv_words` (L32). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/quality_suite.cpp:L23`](../../../../OSS/basalt/src/program/quality_suite.cpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/quality_suite.cpp#L23) | CLI/program implementation with entry points `basalt::program::quality` (L23), `FdGuard` (L29), `f16_to_f32` (L36), `skip_json_value` (L64). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/quality_suite.hpp:L10`](../../../../OSS/basalt/src/program/quality_suite.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/quality_suite.hpp#L10) | CLI/program implementation with entry points `basalt::program::quality` (L10), `RoleFilter` (L12), `parse_role_filter` (L14), `role_filter_name` (L15). Trace parsing, refusal/error paths and model hand-off. |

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

**Coverage ledger:** 15 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
