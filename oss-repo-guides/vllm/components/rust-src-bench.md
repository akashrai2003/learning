# Rust / Src / Bench

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 45

## Component responsibility

This guide groups the tracked files owned by `rust/src/bench` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`rust/src/bench/AGENTS.md#L1`](../../../../OSS/vllm/rust/src/bench/AGENTS.md#L1) | cargo build -p vllm-bench --release |
| [`rust/src/bench/Cargo.toml#L1`](../../../../OSS/vllm/rust/src/bench/Cargo.toml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`rust/src/bench/README.md#L1`](../../../../OSS/vllm/rust/src/bench/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`rust/src/bench/src/backends/mod.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/backends/mod.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/backends/openai_chat.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/backends/openai_chat.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/backends/openai_completions.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/backends/openai_completions.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/backends/openai_responses.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/backends/openai_responses.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/backends/pooling.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/backends/pooling.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/backends/streaming.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/backends/streaming.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/benchmark.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/benchmark.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/cli.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/cli.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/compare.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/compare.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/config.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/config.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/custom.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/custom.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/hf_dataset.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/hf_dataset.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/mod.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/mod.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/multi_turn.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/multi_turn.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/prefix_repetition.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/prefix_repetition.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/progress.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/progress.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/random.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/random.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/random_mm.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/random_mm.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/random_rerank.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/random_rerank.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/sharegpt.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/sharegpt.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/speed_bench.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/speed_bench.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/datasets/timed_trace.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/datasets/timed_trace.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/error.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/error.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/hub.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/hub.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/lib.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/lib.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/main.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/main.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/metrics/calculator.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/metrics/calculator.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/metrics/mod.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/metrics/mod.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/metrics/steady_state.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/metrics/steady_state.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/mm_processor.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/mm_processor.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/multi_run.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/multi_run.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/multi_turn.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/multi_turn.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/output/console.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/output/console.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/output/json.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/output/json.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/output/mod.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/output/mod.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/rate_control.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/rate_control.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/ready_checker.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/ready_checker.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/sweep.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/sweep.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/tiktoken.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/tiktoken.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/src/tokenizer.rs#L1`](../../../../OSS/vllm/rust/src/bench/src/tokenizer.rs#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`rust/src/bench/tests/cli_parity.rs#L1`](../../../../OSS/vllm/rust/src/bench/tests/cli_parity.rs#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`rust/src/bench/tests/python_serve_flags.txt#L1`](../../../../OSS/vllm/rust/src/bench/tests/python_serve_flags.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 45 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
