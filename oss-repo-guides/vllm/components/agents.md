# .Agents

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 34

## Component responsibility

This guide groups the tracked files owned by `.agents` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`.agents/skills/add-cli-arg/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/add-cli-arg/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/check-api-compat/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/check-api-compat/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/check-api-compat/agents/openai.yaml#L1`](../../../../OSS/vllm/.agents/skills/check-api-compat/agents/openai.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.agents/skills/ci-fails-buildkite/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/ci-fails-buildkite/SKILL.md#L1) | .buildkite/scripts/ci-fetch-log.sh --pr <PR> |
| [`.agents/skills/debug-ima/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/debug-ima/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/debug-ima/agents/openai.yaml#L1`](../../../../OSS/vllm/.agents/skills/debug-ima/agents/openai.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.agents/skills/kernel-microbenchmark/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/kernel-microbenchmark/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/kernel-microbenchmark/agents/openai.yaml#L1`](../../../../OSS/vllm/.agents/skills/kernel-microbenchmark/agents/openai.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.agents/skills/kernel-microbenchmark/benchmarks/cupti_microbenchmark.py#L19`](../../../../OSS/vllm/.agents/skills/kernel-microbenchmark/benchmarks/cupti_microbenchmark.py#L19) | FlashInfer CUPTI microbenchmark template with throughput metrics. **Symbols:** `bench_us` (L19), `main` (L26), `run_matmul` (L39). |
| [`.agents/skills/kernel-microbenchmark/benchmarks/graph_replay_benchmark.py#L35`](../../../../OSS/vllm/.agents/skills/kernel-microbenchmark/benchmarks/graph_replay_benchmark.py#L35) | Graph-replay microbenchmark with rotating weight buffers (CUDA and ROCm). **Symbols:** `timeit_graph` (L35), `main` (L62), `make_call` (L77), `call` (L78). |
| [`.agents/skills/kernel-microbenchmark/benchmarks/multi_gpu_gemm_rs.py#L31`](../../../../OSS/vllm/.agents/skills/kernel-microbenchmark/benchmarks/multi_gpu_gemm_rs.py#L31) | Minimal multi-GPU GEMM + reduce-scatter microbenchmark. **Symbols:** `parse_args` (L31), `make_gemm_rs` (L48), `run` (L56), `check_correctness` (L63), `capture_graph` (L91), `benchmark_graphs` (L112), `benchmark_shape` (L153), `main` (L253). |
| [`.agents/skills/model-microbenchmark/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/model-microbenchmark/SKILL.md#L1) | torchrun --nproc-per-node=4 -m vllm.entrypoints.cli.main bench forward \ |
| [`.agents/skills/model-recipes/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/model-recipes/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/model-recipes/agents/openai.yaml#L1`](../../../../OSS/vllm/.agents/skills/model-recipes/agents/openai.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.agents/skills/model-recipes/scripts/read_recipe.sh#L1`](../../../../OSS/vllm/.agents/skills/model-recipes/scripts/read_recipe.sh#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`.agents/skills/pr-checklist/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/pr-checklist/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/checks-by-change.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/checks-by-change.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/artifact-trust.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/artifact-trust.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/authorization.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/authorization.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/cache-and-request-ownership.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/cache-and-request-ownership.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/fetch-and-decoder-policy.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/fetch-and-decoder-policy.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/input-invariants.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/input-invariants.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/parser-and-rendering.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/parser-and-rendering.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/resource-budgets.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/resource-budgets.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/review-vllm-security/references/failure-modes/sensitive-output.md#L1`](../../../../OSS/vllm/.agents/skills/review-vllm-security/references/failure-modes/sensitive-output.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/transformers-upgrade/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/transformers-upgrade/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/transformers-upgrade/agents/openai.yaml#L1`](../../../../OSS/vllm/.agents/skills/transformers-upgrade/agents/openai.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |
| [`.agents/skills/transformers-upgrade/scripts/diff_dumps.py#L17`](../../../../OSS/vllm/.agents/skills/transformers-upgrade/scripts/diff_dumps.py#L17) | Diff two dump_configs.py or dump_model.py outputs, per repo. **Symbols:** `load` (L17), `diff` (L22), `collapse` (L33). |
| [`.agents/skills/transformers-upgrade/scripts/dump_configs.py#L1`](../../../../OSS/vllm/.agents/skills/transformers-upgrade/scripts/dump_configs.py#L1) | Dump the config vLLM resolves for each checkpoint, one JSON line per repo. |
| [`.agents/skills/transformers-upgrade/scripts/dump_model.py#L39`](../../../../OSS/vllm/.agents/skills/transformers-upgrade/scripts/dump_model.py#L39) | Build each model on the meta device and dump what vLLM constructs. **Symbols:** `_meta_safe_to` (L39), `module_attrs` (L50), `dump` (L63), `main` (L98). |
| [`.agents/skills/transformers-upgrade/scripts/find_upstreamed.py#L47`](../../../../OSS/vllm/.agents/skills/transformers-upgrade/scripts/find_upstreamed.py#L47) | List vendored vLLM code that the installed Transformers may make redundant. **Symbols:** `section` (L47), `vendored_configs` (L51), `vendored_processors` (L72), `version_gates` (L86), `upstream_status` (L103), `gh` (L106), `upstream_refs` (L126). |
| [`.agents/skills/triton-kernel-writing/SKILL.md#L1`](../../../../OSS/vllm/.agents/skills/triton-kernel-writing/SKILL.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`.agents/skills/triton-kernel-writing/agents/openai.yaml#L1`](../../../../OSS/vllm/.agents/skills/triton-kernel-writing/agents/openai.yaml#L1) | Configuration consumed by its adjacent build, runtime, or CI entry point; identify the reader and the default/override semantics. |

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

**Coverage ledger:** 34 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
