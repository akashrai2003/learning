# Vllm / Entrypoints / Cli

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 21

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/cli` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/cli/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/cli/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/cli/benchmark/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/cli/benchmark/base.py#L9`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/base.py#L9) | The base class of subcommands for `vllm bench`. **Symbols:** `BenchmarkSubcommandBase` (L9), `add_cli_args` (L15), `cmd` (L20). |
| [`vllm/entrypoints/cli/benchmark/forward.py#L10`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/forward.py#L10) | The `forward` subcommand for `vllm bench`. **Symbols:** `BenchmarkForwardSubcommand` (L10), `add_cli_args` (L17), `cmd` (L21). |
| [`vllm/entrypoints/cli/benchmark/latency.py#L10`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/latency.py#L10) | The `latency` subcommand for `vllm bench`. **Symbols:** `BenchmarkLatencySubcommand` (L10), `add_cli_args` (L17), `cmd` (L21). |
| [`vllm/entrypoints/cli/benchmark/main.py#L23`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/main.py#L23) | The `bench` subcommand for the vLLM CLI. **Symbols:** `maybe_exec_rust_bench` (L23), `_import_bench_subcommand_modules` (L38), `BenchmarkSubcommand` (L50), `cmd` (L57), `validate` (L60), `subparser_init` (L63), `cmd_init` (L99). |
| [`vllm/entrypoints/cli/benchmark/mm_processor.py#L11`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/mm_processor.py#L11) | `vllm bench mm-processor` profiles the multimodal input processor pipeline of **Symbols:** `BenchmarkMMProcessorSubcommand` (L11), `add_cli_args` (L61), `cmd` (L68). |
| [`vllm/entrypoints/cli/benchmark/serve.py#L10`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/serve.py#L10) | The `serve` subcommand for `vllm bench`. **Symbols:** `BenchmarkServingSubcommand` (L10), `add_cli_args` (L17), `cmd` (L21). |
| [`vllm/entrypoints/cli/benchmark/startup.py#L10`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/startup.py#L10) | The `startup` subcommand for `vllm bench`. **Symbols:** `BenchmarkStartupSubcommand` (L10), `add_cli_args` (L17), `cmd` (L21). |
| [`vllm/entrypoints/cli/benchmark/sweep.py#L10`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/sweep.py#L10) | The `sweep` subcommand for `vllm bench`. **Symbols:** `BenchmarkSweepSubcommand` (L10), `add_cli_args` (L17), `cmd` (L21). |
| [`vllm/entrypoints/cli/benchmark/throughput.py#L10`](../../../../OSS/vllm/vllm/entrypoints/cli/benchmark/throughput.py#L10) | The `throughput` subcommand for `vllm bench`. **Symbols:** `BenchmarkThroughputSubcommand` (L10), `add_cli_args` (L17), `cmd` (L21). |
| [`vllm/entrypoints/cli/collect_env.py#L16`](../../../../OSS/vllm/vllm/entrypoints/cli/collect_env.py#L16) | The `collect-env` subcommand for the vLLM CLI. **Symbols:** `CollectEnvSubcommand` (L16), `cmd` (L22), `subparser_init` (L26), `cmd_init` (L37). |
| [`vllm/entrypoints/cli/download_kernels.py#L29`](../../../../OSS/vllm/vllm/entrypoints/cli/download_kernels.py#L29) | The `download-kernels` subcommand for the vLLM CLI. **Symbols:** `_download_flashinfer_kernels` (L29), `DownloadKernelsSubcommand` (L52), `add_cli_args` (L58), `cmd` (L67), `subparser_init` (L70), `cmd_init` (L86). |
| [`vllm/entrypoints/cli/launch.py#L24`](../../../../OSS/vllm/vllm/entrypoints/cli/launch.py#L24) | The base class of subcommands for `vllm launch`. **Symbols:** `LaunchSubcommandBase` (L24), `add_cli_args` (L30), `cmd` (L42), `RenderSubcommand` (L46), `cmd` (L63), `LaunchSubcommand` (L67), `cmd` (L77), `validate` (L83). |
| [`vllm/entrypoints/cli/main.py#L17`](../../../../OSS/vllm/vllm/entrypoints/cli/main.py#L17) | The CLI entrypoints of vLLM. **Symbols:** `maybe_run_omni` (L17), `main` (L39). |
| [`vllm/entrypoints/cli/openai.py#L22`](../../../../OSS/vllm/vllm/entrypoints/cli/openai.py#L22) | The `chat` subcommand for the vLLM CLI. **Symbols:** `_register_signal_handlers` (L22), `signal_handler` (L23), `_interactive_cli` (L30), `_print_chat_stream` (L48), `_print_metrics` (L84), `_print_completion_stream` (L95), `chat` (L117), `_add_query_options` (L137). |
| [`vllm/entrypoints/cli/preload.py#L67`](../../../../OSS/vllm/vllm/entrypoints/cli/preload.py#L67) | The `preload` subcommand for the vLLM CLI. **Symbols:** `_HealthState` (L67), `__init__` (L68), `mark_ready` (L73), `is_ready` (L78), `_build_health_app` (L84), `health` (L88), `_start_health_server` (L94), `_validate_seed_args` (L116). |
| [`vllm/entrypoints/cli/run_batch.py#L21`](../../../../OSS/vllm/vllm/entrypoints/cli/run_batch.py#L21) | The `run-batch` subcommand for vLLM CLI. **Symbols:** `RunBatchSubcommand` (L21), `cmd` (L27), `subparser_init` (L50), `cmd_init` (L69). |
| [`vllm/entrypoints/cli/serve.py#L49`](../../../../OSS/vllm/vllm/entrypoints/cli/serve.py#L49) | The `serve` subcommand for the vLLM CLI. **Symbols:** `ServeSubcommand` (L49), `cmd` (L55), `validate` (L159), `subparser_init` (L162), `cmd_init` (L178), `run_headless` (L182), `signal_handler` (L209), `run_multi_api_server` (L281). |
| [`vllm/entrypoints/cli/snapshot.py#L19`](../../../../OSS/vllm/vllm/entrypoints/cli/snapshot.py#L19) | The `snapshot` subcommand for the vLLM CLI. **Symbols:** `validate_create_args` (L19), `run_create` (L74), `run_inspect` (L81), `run_restore` (L87), `SnapshotSubcommand` (L93), `__init__` (L98), `cmd` (L102), `subparser_init` (L105). |
| [`vllm/entrypoints/cli/types.py#L13`](../../../../OSS/vllm/vllm/entrypoints/cli/types.py#L13) | Base class for CLI argument handlers. **Symbols:** `CLISubcommand` (L13), `cmd` (L19), `validate` (L22), `subparser_init` (L26). |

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

**Coverage ledger:** 21 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 02 — Reproducible Stack and Toolchain](../../../originals/inference-engineering-curriculum/modules/02-reproducible-stack-and-toolchain.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
