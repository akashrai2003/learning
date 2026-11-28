# SGLang repository traversal guide

This guide is a path through the checked-out SGLang implementation, from the user-facing command to scheduling, model execution, cache reuse, kernels, tests, and contribution work. It is written against commit **0d311f2508d8cbdb1d5f9b804a1f39310264f5d1** in `/home/akash-ai/Desktop/OSS/sglang`.

Start with the local links while the checkout is at this revision. The corresponding GitHub links are pinned to the same commit. The [component-guide index](components/README.md) links to subsystem chapters, each with disjoint file-level coverage and source-line links. The complete tracked-path inventory is in [file-inventory.txt](file-inventory.txt); it is a separate companion because the 13,126-path appendix would make this architecture guide unwieldy.

## Read this guide in passes

1. Build the serving mental model and follow the CLI to HTTP startup.
2. Trace one request from the HTTP schema through tokenization and inter-process communication.
3. Follow that request through one normal scheduler iteration, prefill, and a decode step.
4. Study the KV pool and radix prefix tree, then follow attention into one selected backend.
5. Pick one small correctness test and one kernel wrapper; work from contract to implementation to measurement.
6. Only then branch into distributed serving, prefill/decode disaggregation, Rust services, alternate hardware backends, or diffusion.

Keep a trace notebook with one row per transition: owner, input type, state changed, output type, synchronization point, failure mode, and test that covers it. The fastest route to contribution work is understanding these boundaries and their invariants, not memorizing every model-specific file.

## Revision and repository scale

The checkout was clean at the recorded commit when surveyed. The repository has **13,126 tracked files**. Extension counts include source, tests, fixtures, documentation, generated files, and vendored material; they are not counts of production implementation files.

| Tracked family | Count | What it mostly contains |
|---|---:|---|
| Python | 9,726 | Runtime, models, tests, launch/configuration, benchmark and tooling code |
| Rust | 449 | Rust server components, processor, router, API types, tests and support code |
| CUDA headers | 336 | CUDA templates and kernel declarations/implementations |
| MDX documentation | 397 | Docs-site pages, cookbook recipes and guides |
| Markdown | 204 | Repository, developer, test and crate documentation |
| C/C++ headers (`.h`) | 87 | Native interfaces and CPU/CUDA support |
| C++ headers (`.hpp`) | 10 | Template and native-library declarations |
| CUDA source | 55 | Ahead-of-time CUDA kernels and extensions |
| C++ source (`.cpp`) | 46 | CPU operations, extensions, and bindings |
| C++ source (`.cc`) | 5 | Native extensions and glue code |
| HIP source | 8 | AMD kernel implementations |
| HIP headers | 8 | AMD kernel support |

Top-level tracked-file distribution:

| Directory | Files | Role |
|---|---:|---|
| `python/` | 7,175 | Main Python distribution, runtime, kernels, models and diffusion engine |
| `test/` | 3,659 | Registered CI tests, manual tests, fixtures and test harnesses |
| `docs/` | 720 | Mintlify site, docs, cookbook and assets |
| `rust/` | 323 | Rust workspace for API, processor, runtime-server components and benchmarks |
| `sgl-router/` | 308 | Separate Rust gateway/router workspace, KV indexer, docs and tests |
| `scripts/` | 217 | CI, release, build, repository maintenance and development tools |
| `.github/` | 160 | Workflows and automation |
| `benchmark/` | 150 | Serving, model, and kernel measurement harnesses |
| `.agents/` | 112 | Repository agent instructions and reusable contributor workflows |
| `examples/` | 103 | Runnable API and integration examples |
| `tools/` | 85 | Developer-facing utilities and operational tools |
| `docker/` | 32 | Build and runtime images |
| `assets/` | 25 | Project assets |
| `3rdparty/` | 17 | Third-party integration and compatibility code |
| `proto/` | 16 | Protocol Buffer API definitions |
| `.claude/` | 12 | Additional contributor workflow files |
| `.devcontainer/` | 2 | Development container configuration |
| Repository root | 10 | License, README and root-level configuration files |

## Languages, build surfaces, and repository tools

| Surface | Ownership boundary | Start with |
|---|---|---|
| Python | Main installable package and CLI; Python 3.11+, setuptools build, Rust extension integration | [python/pyproject.toml](../../../OSS/sglang/python/pyproject.toml#L1-L22), [CLI entrypoints](../../../OSS/sglang/python/sglang/cli/main.py#L20-L55) |
| Rust | Separate workspace crates for server, processor, API types/codegen, gRPC, multimodal and benchmarks | [rust/Cargo.toml](../../../OSS/sglang/rust/Cargo.toml#L1-L18), [Rust server README](../../../OSS/sglang/rust/sglang-server/README.md) |
| Rust router | Independent `sgl-router` binary/library and KV indexer, deployed before engine endpoints | [router architecture](../../../OSS/sglang/sgl-router/ARCHITECTURE.md), [router manifest](../../../OSS/sglang/sgl-router/Cargo.toml#L1-L20) |
| Native GPU/CPU code | Python wrappers bind AOT C++/CUDA/HIP and JIT Triton/CuTe operations; each backend has its own constraints | [kernel package guide](../../../OSS/sglang/python/sglang/kernels/README.md#L1-L100), [selector](../../../OSS/sglang/python/sglang/kernels/selector.py#L1-L97) |
| Tests | `unittest`/`pytest` files plus literal registration metadata and `test/run_suite.py` discovery | [test layout and commands](../../../OSS/sglang/test/README.md#L12-L62), [registration contract](../../../OSS/sglang/test/README.md#L64-L99) |
| Docs | Mintlify pages, cookbook recipes, code snippets and assets; source lives under `docs/` | [docs contributor instructions](../../../OSS/sglang/docs/AGENTS.md), [docs entry README](../../../OSS/sglang/docs/README.md) |
| Build/CI/operations | Docker variants, CI workflows, release/build scripts, repository tools, protocol schemas and generated bindings | Explore the [component index](components/README.md) under `.github/`, `docker/`, `scripts/`, `tools/`, and `proto/`. |

This guide covers the SGLang checkout; the separate Agent-Reach repository is excluded. SGLang's own `.agents/` contributor files remain part of this repository inventory. These counts and the companion inventory are from `git ls-files` at the pinned revision. The inventory and component guide tables are file-coverage evidence, **not evidence that every line of all 13,126 files has been reviewed**. This guide deeply traces the central serving and cache paths and surveys all tracked path families. Generated artifacts, data fixtures, images, model-specific branches, vendor files and hardware-specialized tests still need to be read when a concrete change reaches them.

## The serving mental model

SGLang is both a serving runtime and a broader inference toolkit. Its central runtime is usually called SRT (SGLang Runtime). The important split is between:

- **Control and request preparation:** CLI, server configuration, API validation, tokenization, request state and response formatting.
- **Scheduling and device execution:** request admission, continuous batching, prefix/KV memory management, model forward passes, sampling and device-specific kernels.

An HTTP request does not normally execute the model inside its route handler. The main process owns the HTTP server and tokenizer-facing coordination; the scheduler and detokenizer run in subprocesses and communicate through process channels. Model workers then coordinate across tensor/pipeline/data-parallel ranks. This division lets tokenization and request I/O continue while GPU work is running, but it makes ownership, cancellation, and message contracts central design concerns.

```mermaid
flowchart LR
    C[Client] -->|direct| CLI[sglang serve / server args]
    C -->|optional gateway| R[sgl-router]
    R -->|selected engine| CLI
    CLI --> HTTP[HTTP API process]
    HTTP --> TM[TokenizerManager]
    TM -->|tokenized request over IPC| S[Scheduler process]
    S --> Q[Queues and batch planner]
    Q --> W[TpModelWorker / distributed ranks]
    W --> MR[ModelRunner]
    MR --> A[Model layers and RadixAttention]
    A --> KB[Selected attention backend and kernels]
    KB --> KV[KV pools and RadixCache]
    W -->|token ids / result| S
    S --> D[DetokenizerManager]
    D --> TM
    TM --> HTTP
    HTTP -->|JSON or SSE stream| C
```

The diagram shows the conceptual path, not every optional route. `sgl-router` can sit in front of one or more SGLang engine endpoints and chooses a worker; the engine then runs the runtime path shown. Rust API-server mode changes the HTTP/tokenizer edge inside the SGLang engine while the Python scheduler and model workers still execute the GPU work. Ray mode, native gRPC, encoder-only services, disaggregated prefill/decode, alternate hardware backends, and diffusion add other process and transport paths.

## Source anchors for the main path

The local link opens the file and line span in the Desktop checkout. Each upstream link uses the full commit above.

| Step | What to read | Why it matters |
|---|---|---|
| 1. CLI dispatch | [cli/main.py:L20-L55](../../../OSS/sglang/python/sglang/cli/main.py#L20-L55) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/cli/main.py#L20-L55) | The command keeps imports for `serve` and `generate` lazy. That avoids loading heavy runtime dependencies merely to print the version or help. |
| 2. Serve selection | [cli/serve.py:L188-L235](../../../OSS/sglang/python/sglang/cli/serve.py#L188-L235) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/cli/serve.py#L188-L235) | Normalizes the CLI request and chooses a backend before the runtime is launched. Study model-type detection and plugin loading here. |
| 3. Server mode | [launch_server.py:L17-L56](../../../OSS/sglang/python/sglang/launch_server.py#L17-L56) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/launch_server.py#L17-L56) | Branches among encoder-only, Ray, and default HTTP launch paths. The CLI entry point is in `python/sglang/cli`; `python -m sglang.launch_server` remains supported. |
| 4. Configuration | [server_args.py:L253-L330](../../../OSS/sglang/python/sglang/srt/server_args.py#L253-L330) · [argument preparation](../../../OSS/sglang/python/sglang/srt/server_args.py#L758-L810) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/server_args.py#L253-L330) | `ServerArgs` is the large configuration surface. Follow resolution, validation, and publication as distinct stages; a flag may be parsed successfully but invalid for a selected model/backend combination. |
| 5. API contract | [io_struct.py:L220-L300](../../../OSS/sglang/python/sglang/srt/managers/io_struct.py#L220-L300) · [input normalization](../../../OSS/sglang/python/sglang/srt/managers/io_struct.py#L477-L550) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/io_struct.py#L220-L300) | `GenerateReqInput` is a broad contract for text, token IDs, embeddings, media, sampling, logprobs, and batching. Normalization turns flexible API input into an internal request shape. |
| 6. HTTP handling | [http_server.py:L978-L1035](../../../OSS/sglang/python/sglang/srt/entrypoints/http_server.py#L978-L1035) · [server launch](../../../OSS/sglang/python/sglang/srt/entrypoints/http_server.py#L3334-L3398) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/entrypoints/http_server.py#L978-L1035) | The route checks the request contract, handles header overrides, and creates a streaming or non-streaming response. Disconnect cancellation has its own semantics and must not be mislabeled as malformed input. |
| 7. Engine processes | [Engine definition](../../../OSS/sglang/python/sglang/srt/entrypoints/engine.py#L266-L320) · [process launch](../../../OSS/sglang/python/sglang/srt/entrypoints/engine.py#L1196-L1225) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/entrypoints/engine.py#L1196-L1225) | The engine wires tokenizer manager, scheduler subprocesses, detokenizer subprocesses, sockets, readiness, watchdogs and startup checks. Trace who owns each port and who cleans it up. |
| 8. Tokenization and request state | [TokenizerManager](../../../OSS/sglang/python/sglang/srt/managers/tokenizer_manager.py#L627-L750) · [request flow](../../../OSS/sglang/python/sglang/srt/managers/tokenizer_manager.py#L1099-L1175) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/tokenizer_manager.py#L1099-L1175) | Normalizes input, applies gates and LoRA resolution, tokenizes, creates request state, sends work to the scheduler, and waits for streamed results. Follow cleanup for failures before and after dispatch. |
| 9. Scheduler loop | [Scheduler](../../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L518-L590) · [normal event loop](../../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L2244-L2280) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L2244-L2280) | The loop ingests requests, observes pause/elastic state, gets a plan, runs a batch, processes output, and checks invariants. Start here before reading scheduler mixins. |
| 10. Batch policy | [batch selection](../../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L4449-L4515) · [ScheduleBatch](../../../OSS/sglang/python/sglang/srt/managers/schedule_batch.py#L2008-L2075) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L4449-L4515) | Understand how running decode rows and new prompt work are merged, filtered, deferred, chunked or retracted. `ScheduleBatch` carries the state needed by the forward path. |
| 11. Execute and publish | [run_batch](../../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L5526-L5589) · [process_batch_result](../../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L6043-L6110) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L5526-L5589) | Separates GPU forward launch from response processing, counters, metrics, cache backups, and health signaling. This is where overlap and disaggregation complicate the basic loop. |
| 12. Worker and model | [TpModelWorker](../../../OSS/sglang/python/sglang/srt/managers/tp_worker.py#L291-L360) · [generation forward](../../../OSS/sglang/python/sglang/srt/managers/tp_worker.py#L640-L705) · [ModelRunner forward](../../../OSS/sglang/python/sglang/srt/model_executor/model_runner.py#L1984-L2065) · [pinned upstream](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/model_executor/model_runner.py#L1984-L2065) | The worker forms a `ForwardBatch`; the runner handles graph/eager mode, instrumentation and model execution; the model returns logits/features for sampling and publication. |

### Follow one request in detail

1. Begin with `sglang serve` and the model/backend selection in the CLI. Record which arguments remain untouched for the selected backend.
2. Read the HTTP handler and its contract check. The handler is intentionally small relative to the runtime: it validates, streams, and delegates.
3. Trace `GenerateReqInput` into `TokenizerManager.generate_request`. Track request ID, normalized batch size, prompt token IDs, adapter identity, and request state as separate facts.
4. Find `_send_one_request` and the matching scheduler receive/ingest path. Draw the exact message type and channel; do not infer a queue protocol from a class name.
5. In `Scheduler.event_loop_normal`, trace one extend/prefill iteration and then a decode iteration. Note what changes in the request, sequence lengths, batch shape, and KV allocator.
6. Follow `TpModelWorker.forward_batch_generation` into `ModelRunner.forward`. Keep the distinction between schedule metadata and device `ForwardBatch` explicit.
7. Return through `process_batch_result`, the detokenizer, and tokenizer manager output collection. Verify how one token becomes a response chunk and how an abort/disconnect removes request state.

The normal loop is a learning baseline. Once it makes sense, compare `event_loop_overlap`, chunked prefill, speculative decoding, and prefill/decode disaggregation. Those are separate scheduling modes with different in-flight state and completion ordering; do not assume one loop explains them all.

## KV memory and radix prefix reuse

SGLang separates several related objects. A request-to-token pool maps active request rows to token positions. A token-to-KV allocator owns physical KV blocks/pages. A prefix cache maps a logical prefix key onto reusable KV locations. `ScheduleBatch` and `Req` carry the per-request views used by the scheduler and worker.

- [BasePrefixCache contract](../../../OSS/sglang/python/sglang/srt/mem_cache/base_prefix_cache.py#L482-L560) defines common match/insert/evict APIs and result objects.
- [RadixCache](../../../OSS/sglang/python/sglang/srt/mem_cache/radix_cache.py#L282-L380) initializes the tree, page-size policy, eviction strategy, cache events and metrics.
- [Prefix lookup](../../../OSS/sglang/python/sglang/srt/mem_cache/radix_cache.py#L369-L423) finds the longest matching prefix. Study the docstring: matching includes token IDs and an optional `extra_key`; page alignment may shorten the usable prefix, and a split can refine a node boundary.
- [Insert](../../../OSS/sglang/python/sglang/srt/mem_cache/radix_cache.py#L433-L470) inserts page-aligned keys and associated KV indices; it must account for duplicate KV that can now be released.
- [Eviction](../../../OSS/sglang/python/sglang/srt/mem_cache/radix_cache.py#L559-L606) considers evictable leaves, releases allocator segments, removes nodes, and updates events/metrics.
- [KV pool implementations](../../../OSS/sglang/python/sglang/srt/mem_cache/memory_pool.py#L2289-L2355) show how MHA KV backing storage differs from logical prefix-tree metadata.

The core invariant is ownership: a cache hit can reuse KV only when prompt identity and namespace rules agree, and a node cannot be evicted while a live request still holds its prefix. Trace lock references, page boundaries, allocator indices, and completion/retraction cleanup together. A cache bug often looks like a model correctness bug because the wrong hidden state is reused.

Study the alternate cache paths only after the baseline RadixCache: sliding-window and pure-SWA cache, Mamba/linear-state cache, unified cache/tree, host-tier HiCache, sparse/model-specific caches, and disaggregated KV transfer. The `mem_cache` directory is a subsystem family rather than one interchangeable implementation.

## Attention and model execution

[RadixAttention construction and forward](../../../OSS/sglang/python/sglang/srt/layers/radix_attention.py#L60-L223) owns model-layer attention metadata and routes execution according to the current forward mode/backend. It is not itself one universal attention kernel. The common [AttentionBackend contract](../../../OSS/sglang/python/sglang/srt/layers/attention/base_attn_backend.py#L85-L150) describes metadata setup across eager, CUDA graph capture, and replay; backend registration begins in [attention_registry.py](../../../OSS/sglang/python/sglang/srt/layers/attention/attention_registry.py#L44-L95).

To see a familiar transformer in this architecture, read the model path in [models/llama.py](../../../OSS/sglang/python/sglang/srt/models/llama.py#L315-L470), then its attention class at [LlamaAttention](../../../OSS/sglang/python/sglang/srt/models/llama.py#L168-L260). Follow its projection shapes into RadixAttention, the backend metadata, KV writes, and the output projection. Repeat with one architecture that uses MLA, sliding windows, a hybrid state-space layer, or MoE to see where model-specific contracts enter.

Important comparisons while reading:

- **Prefill versus decode:** prefill handles many prompt tokens; decode commonly advances one token per live request. Their shapes, memory bandwidth, scheduling pressure, and preferred kernels differ.
- **Eager versus CUDA graph:** graph capture needs stable shape/storage behavior and work partitioned between metadata preparation outside the graph and replayable operations inside it.
- **Model wrapper versus kernel:** the wrapper owns layout, dtype, scale, and dispatch assumptions. A kernel is only correct if the wrapper supplies the contract it expects.
- **Backend names versus actual dispatch:** platform, model configuration, dtype, head dimensions, graph mode, and optional dependencies can select different implementations. Read the registry and selector as well as the kernel itself.

## Python systems engineering lessons from this codebase

SGLang is a valuable production-Python study because its Python code owns public contracts, async request handling, multi-process coordination, model-specific dispatch, and accelerator control. Use examples rather than cargo-culting individual style choices.

1. **Make public inputs explicit and normalize once.** `GenerateReqInput` accepts multiple valid forms. Its normalization and validation should establish a narrower internal shape so downstream scheduling is not forced to re-check every API union.
2. **Separate wire types from execution state.** External request schemas, tokenized IPC messages, `Req`, `ScheduleBatch`, and `ForwardBatch` each have different ownership and lifetime. Preserve those boundaries in new features instead of passing an unstructured dictionary deep into the runtime.
3. **Treat async cancellation as a first-class state transition.** HTTP clients disconnect, generation is aborted, and the scheduler must release resources. Ensure an async generator has a clear cancellation path and that request-state tables are cleaned even if failure occurs before dispatch.
4. **Keep event loops free of blocking work.** Model loading, blocking waits, GPU synchronization, and file/network I/O belong on deliberate worker/process boundaries. When unavoidable synchronization exists, identify which stream or process owns it and measure its cost.
5. **Make process ownership visible.** The server has multiple long-lived actors and sockets. Document which process creates a socket, which closes it, and how child failure reaches the parent watchdog. Do not hide that lifecycle behind a generic helper.
6. **Validate configuration before starting expensive work.** `ServerArgs` supports many models, platforms, parallelism settings, optional features and plugins. Resolve defaults and validate combinations before subprocesses and GPU allocations start; keep secret redaction separate from operational logging.
7. **Use lazy imports for optional and expensive components.** The CLI and platform dispatch avoid loading CUDA-heavy or vendor-specific modules for commands that do not need them. This improves startup and makes CPU-only tooling possible.
8. **Choose data structures for the hot path.** Request validation can use richer Python/Pydantic machinery at boundaries; token loops, batch metadata, and per-token state need compact representations and predictable allocation. Measure before moving logic to native code.
9. **Keep instrumentation outside correctness decisions.** Counters, traces, and metric labels should not silently change scheduling semantics. Record the same batch identity across schedule, forward, and result handling so a trace can be reconstructed.
10. **Design compatibility around behavior, not just signatures.** Model parsers, tokenizers, sampling parameters, plugins, and backend APIs evolve. A change needs tests for supported input forms and observable output, not only a type-correct call.
11. **Use narrow errors and cleanup scopes.** Distinguish invalid input, unavailable backend, user cancellation, worker failure, and transient network/model fetch failure. Preserve exception context and ensure partially-created request state or device allocations are released.
12. **Benchmark the full contract.** Report whether a number includes model load, tokenization, prompt prefill, decode, transport, streaming, warmup, and synchronization. Compare the same prompt distribution and output lengths; do not compare kernel-only and end-to-end latency as if they were equivalent.

The repository targets Python **3.11+** in `python/pyproject.toml`, defines the `sglang` console entry point there, and keeps optional dependency groups for areas such as diffusion, Ray, tracing, and tests. Read the package metadata before changing imports or adding dependencies.

## C++, CUDA, Triton, and low-level performance work

The repository includes AOT CUDA/C++ code and JIT kernel code. Start from the Python caller and its tests; do not begin by reading a large `.cu` file without knowing its tensor layout and semantic oracle.

- [Kernel package guide](../../../OSS/sglang/python/sglang/kernels/README.md#L1-L100) explains the package organization and kernel development concepts.
- [Kernel selector](../../../OSS/sglang/python/sglang/kernels/selector.py#L1-L97) resolves an operation against a platform/backend-specific implementation.
- AOT bindings and native operation files live below [kernels/aot/csrc](../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.cu#L1-L100). Read the Python registration/wrapper, C++ binding, CUDA launch, and test as one vertical slice.
- JIT implementations and helpers live below `python/sglang/kernels/jit`; device-specific code is further divided by architecture/operation. The wrapper should state supported device, dtype, strides, shapes, alignment, and numerical tolerance.
- Attention backends live under `python/sglang/srt/layers/attention`; operation implementations also live under `python/sglang/kernels/ops`. The SRT layer decides which contract a kernel receives.
- CPU and alternate accelerator code appears beside platform-specific implementations and under hardware backends. Do not assume an NVIDIA change is a complete implementation for ROCm, XPU, NPU, MUSA, MLX, or CPU.

For each kernel, write down the mathematical reference, tensor dimensions and strides, index mapping, loads/stores, synchronization, temporary storage, launch geometry, architecture assumptions, and error tolerance. Then inspect:

1. Reference implementation and correctness test.
2. Python wrapper and dispatch/registration path.
3. Kernel input metadata and any precomputed attention/KV metadata.
4. Device implementation, launch parameters and specialization conditions.
5. Benchmark with warmup, repeated measurements, and synchronization handled consistently.
6. Profiler evidence: memory traffic, occupancy, stalls, launch overhead, register pressure, and whether the path is even reached.

For CUDA graphs, test capture and replay separately from eager execution. For multi-stream code, identify stream waits and buffer lifetimes. For low-bit or fused operations, derive the quantization/rounding contract and compare against an independent high-precision reference before optimizing. A fast kernel with a wrong cache layout is a serving correctness bug, not a microbenchmark win.

Use `test/registered/kernels/ops/<group>` for correctness and `test/registered/kernels/benchmark/<group>` for registered benchmark coverage, mirroring the operator family. The testing guide requires literal CI registration metadata so suite discovery can analyze tests. Avoid adding a benchmark-only test where a correctness test is needed, and avoid testing only one shape if dispatch has shape-dependent branches.

## Rust and the separate router

The repository has a Rust workspace under `rust/` with API types/code generation, processor, gRPC and server/runtime crates, multimodal support, and benchmark components. Its workspace manifest is [rust/Cargo.toml](../../../OSS/sglang/rust/Cargo.toml#L1-L45). The API processor contains request normalization, OpenAI-compatible rendering, reasoning/tool parsing, and model-specific format handling; one entry point is [processor openai chat](../../../OSS/sglang/rust/sglang-processor/src/openai/chat.rs#L1-L100). The Rust server's tokenizer and request channels are split into focused modules rather than one server file.

The top-level [sgl-router architecture document](../../../OSS/sglang/sgl-router/ARCHITECTURE.md) describes another Rust system: a gateway that discovers engines and routes requests according to load, cache affinity, session, and admission policy. Begin with [router main](../../../OSS/sglang/sgl-router/src/main.rs#L1-L100), its policy contracts, and [cache-aware selection](../../../OSS/sglang/sgl-router/src/policies/cache_aware.rs#L1-L150). The router is not the GPU model executor. It observes engines and chooses where requests go; SRT performs inference. Read the router README, architecture, reference and benchmarks before changing policy behavior.

For Rust, study ownership and borrow lifetimes in the message/response path, `Result` error context, Tokio task and channel lifetimes, cancellation and shutdown, and serialization parity across Python/Rust APIs. Prefer tests that establish the same wire contract on both sides. Generated files under Rust API types should be changed through their generator/schema source, not hand-edited without understanding the regeneration workflow.

### Rust HTTP mode inside the SGLang engine

The Rust server is an alternate engine front end, not a replacement for SRT scheduling or GPU model execution. The Python wrapper describes the boundary: it replaces the Python API server, `TokenizerManager` and `DetokenizerManager` with Rust threads inside the scheduler process ([RustServer wrapper](../../../OSS/sglang/python/sglang/srt/rust_server/server.py#L1-L8)). Its in-process ring sends normalized Rust requests to the Python scheduler and brings scheduler output back to Rust ([scheduler ring ingress/egress](../../../OSS/sglang/python/sglang/srt/rust_server/server.py#L856-L885), [Rust runtime channel ownership](../../../OSS/sglang/rust/sglang-server/src/utils/runtime.rs#L45-L60)).

Trace this path:

1. Python launches the embedded Rust server through `RustServer.launch`; this mode is gated by configuration and generation-model support ([launch and model gate](../../../OSS/sglang/python/sglang/srt/rust_server/server.py#L468-L500)).
2. Rust builds bounded channels between API intake, tokenizer, multimodal workers, Python scheduler, output dispatcher, and detokenizer ([channel construction](../../../OSS/sglang/rust/sglang-server/src/utils/runtime.rs#L379-L410)). It creates one transport-neutral `CoreHandle` shared by HTTP/gRPC listeners ([core/listener setup](../../../OSS/sglang/rust/sglang-server/src/utils/runtime.rs#L563-L654)).
3. The HTTP `/generate` adapter decodes and normalizes a request, rejects malformed input before scheduler submission, then delegates single/batched work ([native generate endpoint](../../../OSS/sglang/rust/sglang-server/src/api_server/http/native_api.rs#L613-L694)). `CoreHandle` owns admission, in-flight drain tracking, request registration, and cancellation identity ([generation admission](../../../OSS/sglang/rust/sglang-server/src/api_server/handlers/generate.rs#L25-L42)).
4. Rust `TokenizerManager::Intake` arbitrates aborts, cancellation-safe admission, tokenization/multimodal returns, and the scheduler handoff ([intake event loop](../../../OSS/sglang/rust/sglang-server/src/tokenizer_manager/to_scheduler.rs#L94-L138)). Python's `RustServer.drain` receives that request at the normal scheduler boundary. Scheduler/model/KV logic therefore remains the same system studied in the main path, with a different front-end and transport handoff.
5. Scheduler output returns through the second ring. Rust's response dispatcher decodes output batches and routes each request by `Rid` to exactly one detokenizer shard ([dispatcher](../../../OSS/sglang/rust/sglang-server/src/tokenizer_manager/from_scheduler.rs#L50-L112)); the detokenizer keeps per-request incremental UTF-8/token state ([detokenizer contracts](../../../OSS/sglang/rust/sglang-server/src/tokenizer_manager/detokenizer.rs#L1-L49)). The HTTP adapter then produces unary JSON or SSE frames. Malformed scheduler output is an internal server error path, distinct from client request validation.

This is a strong Python/Rust boundary exercise: compare the shared request types and serialization, preserve Python/Rust error parity, understand bounded-channel backpressure and the separate abort lane, and inspect in-flight drain semantics before changing cancellation or shutdown. The standalone `sgl-router` sits outside this embedded-server path: it routes across SGLang engine endpoints and never owns the model scheduler.

## Diffusion and multimodal generation

`python/sglang/multimodal_gen` is a large engine family inside the same Python package, not merely a few extra request fields on the autoregressive server. It has applications, configs, runtime, loaders, pipelines, stages, model components, benchmarks, tests and native support. Start with its [README](../../../OSS/sglang/python/sglang/multimodal_gen/README.md), the runtime launch/server-argument code, and the pipeline stage contracts. Trace a request through config selection, component residency, model loading, pipeline stages and output serialization. Then inspect hardware-specific attention and memory behavior.

Keep the boundary clear: the main SRT request path and the diffusion runtime share packaging, hardware, kernel and operational infrastructure, but their scheduling and pipeline semantics are different. The repository's `docs/` tree also contains a large cookbook and platform documentation. This guide is outside the Mintlify site; if you later add pages to `sglang/docs`, follow the repository's `docs/AGENTS.md` requirements and verify flags against source.

## Tests, docs, benchmarks, and development workflow

Read the repository's [test system overview](../../../OSS/sglang/test/README.md), then browse a small CI-registered test before copying its pattern. The main distinction is:

- `test/registered/` contains tests discovered by the suite runner and carries CI registration metadata.
- `test/manual/` contains local, special-hardware, expensive, or debugging workflows not run as normal CI registrations.
- Rust crates have unit, integration and parity tests under their own `tests/` trees.
- `python/sglang/test/` contains reusable test support, model lists, fixtures, runners and utilities; it is not a replacement for `test/registered`.
- `benchmark/` and `benchmark/kernels/` measure performance and should not be confused with correctness coverage.

The repository README recommends the development container and editable installation from the repository root: `pip install -e "python"` ([development setup](../../../OSS/sglang/README.md#L84-L92)). `python/pyproject.toml` targets Python 3.11+ and declares build-time PyTorch/Rust-extension requirements ([package metadata](../../../OSS/sglang/python/pyproject.toml#L1-L22)). The test guide documents these local entrypoints ([exact test commands and suite registration](../../../OSS/sglang/test/README.md#L40-L99)):

```bash
# From /home/akash-ai/Desktop/OSS/sglang
python3 test/registered/kernels/ops/elementwise/test_add_constant.py
python3 test/run_suite.py --hw cpu --suite base-a-test-cpu
python3 test/run_suite.py --hw cuda --suite base-a-test-1-gpu-small
```

Start with a CPU-only test when possible. Before running a GPU suite, check the test's registered hardware, model fixture, memory requirement, CI stage and estimated time; kernel tests may compile JIT code or download model assets. For Rust, inspect workspace membership before building: `rust/Cargo.toml` defines the workspace and excludes the `sglang-radix-tree` extension crate ([workspace](../../../OSS/sglang/rust/Cargo.toml#L1-L18)); `sgl-router/Cargo.toml` defines an independent router/indexer workspace ([router workspace](../../../OSS/sglang/sgl-router/Cargo.toml#L1-L19)). Example focused commands from the corresponding roots are `cargo test -p sglang-processor` and `cargo test`; exact features and platform requirements are crate-specific. This guide did not execute build, test, benchmark, or GPU commands.

For a feature contribution, use this sequence:

1. Search docs, source, issues, and tests for the existing contract and similar implementation.
2. Reproduce one externally visible failure with the narrowest test/harness possible.
3. Find the owner of the invariant: API schema, tokenizer, scheduler, cache, model wrapper, backend, kernel, or router.
4. Make the smallest change that preserves neighboring modes and platform dispatch.
5. Add regression coverage at the boundary that failed, plus any parity test required across Python/Rust or backends.
6. Run the lightest relevant test first, then required broader tests; keep raw output and exact hardware/software details.
7. Benchmark only after correctness passes. Explain changes in semantics, memory footprint and performance separately.
8. Review generated files, dependency changes, optional imports, docs, compatibility, and shutdown behavior before opening a PR.

SGLang's test README specifies that CI registrations use literal metadata values because the suite scanner parses them statically. It also documents GPU-cost limits and recommends reusing a server across related test methods. Treat those as project-specific contribution constraints, not generic pytest conventions.

## A staged learning curriculum

### Stage 0 — Serving and Python foundations

Learn tokenization, prompt and decode steps, logits and sampling, KV bytes per token, prefill/decode throughput, batching, and tensor/data parallelism. In Python, practice dataclasses/typed models, async generators, multiprocessing, queues, lock/condition semantics, context managers, profiling and writing deterministic tests.

### Stage 1 — Public API and package boundary

Read package metadata, CLI dispatch, `ServerArgs`, request schemas, and one API handler. Draw validation and normalization stages. Create a small client that sends one text prompt, one batch, a streaming request, and an invalid request; inspect response and error boundaries.

### Stage 2 — Process topology and lifecycle

Read engine subprocess launch and tokenizer/detokenizer managers. Draw process ownership for HTTP, tokenizer, scheduler, detokenizer, model workers, watchdog and sockets. Trace startup failure and graceful shutdown as carefully as successful startup.

### Stage 3 — Scheduler and request state

Read the normal loop, `get_next_batch_to_run`, `run_batch`, `process_batch_result`, and the `ScheduleBatch` state. Implement a notebook-sized scheduler simulator with prefill queue, running decode batch, token budget, cancellation and output accounting; compare it to `srt/debug_utils/schedule_simulator`.

### Stage 4 — KV pool and prefix cache

Read `BasePrefixCache`, `RadixKey`, `RadixCache`, allocator pools and one cache test. Hand-trace two requests with a common prefix, a page-size boundary, one active locked node, one released request and eviction. Write down where the physical KV index moves and when memory can be freed.

### Stage 5 — Model and attention path

Read a Llama block, model runner, worker forward and one attention backend. Follow Q/K/V shapes, RoPE, KV write/read, output projection, logits, sampling and output token. Compare eager and graph paths; then inspect one backend implementation selected by your hardware.

### Stage 6 — Kernel development

Pick one operation with a small reference: an elementwise kernel before attention or a fused normalization before GEMM. Read wrapper, selector, native/JIT implementation, correctness test and benchmark. Change one shape or dtype specialization in a local experiment, derive a reference result, and collect profiler evidence. Do not start by porting a large attention kernel.

### Stage 7 — Distributed and advanced modes

Study tensor parallel collectives, data-parallel attention, expert parallelism, pipeline parallelism, overlap scheduling, speculative decoding and prefill/decode disaggregation one at a time. For each, draw new process/rank state and synchronization points. Read Rust server/API paths and the separate `sgl-router` only when working in those systems.

### Stage 8 — Diffusion, alternate backends, and integration

Choose one specific platform/model. Trace its launcher, backend registration, model implementation, memory path, attention implementation, tests, docs and benchmark. Avoid treating a platform directory or model directory as if all files are exercised by every server launch.

## File-family coverage map

This map connects the large inventory to study intent. The counts are tracked-file counts at the pinned commit, not a claim that every path is production runtime code.

| Family | Tracked files | Traversal question |
|---|---:|---|
| `python/sglang/cli`, `launch_server.py`, `srt/server_args.py` | within `python/` | What does the command select, validate, resolve, and launch? |
| `python/sglang/srt/entrypoints` | within `python/` | How do HTTP, OpenAI-compatible APIs, gRPC, embeddings, health and streaming delegate to runtime state? |
| `python/sglang/srt/managers` | within `python/` | Which process owns request queues, scheduler state, tokenization, outputs, metrics and worker dispatch? |
| `python/sglang/srt/mem_cache` | within `python/` | How are token positions, physical KV pages, prefix nodes, host storage, and eviction coordinated? |
| `python/sglang/srt/model_executor`, `model_loader`, `models` | within `python/` | How are model files/configuration loaded and how does a model receive a forward batch? |
| `python/sglang/srt/layers` and `hardware_backend` | within `python/` | Which layer contract and backend are chosen for a device/model/dtype/mode? |
| `python/sglang/kernels` | within `python/` | How are JIT/AOT operations selected, bound, validated and measured? |
| `python/sglang/multimodal_gen` | within `python/` | How do pipeline, loader, component residency and modality-specific runtime differ from SRT? |
| `python/sglang/lang`, `api`, `benchmark`, `tools` | within `python/` | Which user-facing DSL/client or measurement tool helps reproduce runtime behavior? |
| `test/registered` | 3,376 | What behavior is an explicit CI contract and for which hardware/model tier? |
| `test/manual` | 279 | Which hardware-specific or exploratory tests are not regular CI registrations? |
| `python/sglang/test` | 271 | Which reusable fixtures, model constants, runners and support utilities underpin tests? |
| `rust/` | 323 files | Which API, processor, server, gRPC, multimodal and benchmark behavior is implemented in Rust? |
| `sgl-router/` | 308 files | How are engines discovered, admitted and selected without executing the model itself? |
| `proto/` | 16 files | Which versioned RPC/API contracts are generated into client/server code? |
| `docs/` | 720 files | Which developer guide, API reference, hardware page, or cookbook describes a supported workflow? |
| `benchmark/` | 150 files | Does a measurement isolate kernels, model throughput, scheduling, or whole-service latency? |
| `scripts/`, `.github/`, `docker/`, `tools/` | 494 files combined | How are development, CI, images, releases and repository maintenance automated? |
| `3rdparty/`, assets, fixture/model/config data, generated directories | remainder | Is a file vendored, generated, test-only, model data, runtime resource, or source of truth? |

Some table rows are nested within the top-level totals; do not sum them with the top-level distribution. Use the complete [path inventory](file-inventory.txt) and [component-guide index](components/README.md) to identify every tracked file, including hidden contributor instructions, test fixtures, images, generated bindings, model examples and third-party material.

## Deep-read record and limits

The central paths linked above were inspected at this revision, including CLI dispatch, launch mode, request schema and normalization, HTTP streaming, tokenizer-manager flow, engine subprocess ownership, the normal scheduler loop, batch selection/execution/result handling, radix prefix matching/insertion/eviction, attention routing, worker-to-runner execution, the package metadata, test-system documentation, and Rust/router file families. Repository-wide tracked-file counts and every tracked path were inventoried.

The checkout contains over thirteen thousand tracked files, including thousands of CI tests, hardware-specific implementations, generated code, fixtures and binary assets. This pass does **not** establish that every line in every file was read. When a contribution touches a family not deeply covered above, use the inventory to find the owning path and read its implementation, tests, generator/source-of-truth, relevant docs, and neighboring backend variants before changing it. The guide is intended to make that work systematic and to avoid presenting an unverified claim of total line-by-line review.
