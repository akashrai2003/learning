# Strata: from product boundary to kernel internals

Strata is a local-inference project with three product layers: a Tauri desktop carrier and Node App Host, a Python Terminal/Control plane, and a model runtime with CUDA/HIP plus separate SYCL and Metal source trees. The project’s own reference identifies the main current families as Qwen3.8-Flash-Next and Qwen3.6-35B-A3B. This is a study map for the checkout at [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md), not a claim that all 8,592 tracked files have been hand-read line by line.

**Snapshot:** `4560d03793482ef367294cfbd86a4df8d5679e72` · 8,592 Git-tracked paths · local checkout `Desktop/OSS/Strata`. Component ledgers assign every tracked path once. Code links use immutable GitHub line anchors for this same revision; report data, fixtures, binaries, generated files, and third-party snapshots are explicitly treated as evidence/provenance or coverage inventory.

## Mental model

The user-facing layers do not duplicate the model engine. The desktop Rust shell starts the Node host and owns the native window/process boundary. The Host owns its HTTP API, app UI services, and engine lifecycle. The Terminal CLI plans setup/launch/connect/monitor work; `strata_control` owns much of the shared install/update/resource-management machinery. The Python API server adapts OpenAI/Anthropic requests to a resident engine process. The C++ engine loads the model, plans scarce device memory, streams or computes routed experts, and produces verified tokens.

The headline architecture is a MoE memory-sharing system: GPU-resident dense weights and hot experts operate alongside the experts kept in system memory; host/device transfer, caches, KV placement, prompt processing, and speculative draft/verify paths determine whether that sharing works on a particular machine. Validate the exact model/backend claim against [`docs/AI_REFERENCE.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/AI_REFERENCE.md), [`docs/HOW_IT_WORKS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md), and [`docs/DETAILS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md).

## First-pass traversal

1. **Product contract:** read [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md), [`docs/AI_REFERENCE.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/AI_REFERENCE.md), then [`docs/HOW_IT_WORKS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md). Separate stable project boundaries from dated performance claims.
2. **Build and model artifact:** follow [`engine/CMakeLists.txt`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/CMakeLists.txt#L1-L42) into [`engine/cmake/strata_gpu_engine.cmake`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/strata_gpu_engine.cmake#L1-L40); then read [`engine/src/artifact/gguf_reader.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader.cpp#L1-L28) and [`engine/src/core/weights.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/core/weights.cpp#L1-L40). Learn what metadata is trusted before following a tensor into execution.
3. **Memory plan and runtime startup:** compare [`engine/src/plan/plan_main.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/plan/plan_main.cpp#L1-L34), [`engine/src/core/device_main.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/core/device_main.cpp#L1-L45), and [`engine/src/core/load_main.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/core/load_main.cpp#L1-L45). The probe, planner, and loader each answer a different question.
4. **Token generation:** use [`engine/src/program/generate.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/generate.cpp#L3660-L3685) as the driver, then take one route through [`engine/src/core/expert_cache.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/core/expert_cache.cpp#L1-L40), [`engine/src/spec/controller.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/spec/controller.cpp#L1-L55), and a kernel/parity pair. The driver is large and has conditional paths: build a small call graph rather than reading it linearly.
5. **Serving API:** start at [`terminal/serve/server.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server.py#L1-L70), identify the protocol adapter in `terminal/serve/server_parts/`, then follow its Engine boundary to the child-process adapter. Use server test guides to examine malformed requests, cancellation, stream boundaries, and error mappings.
6. **Terminal orchestration:** compare [`terminal/strata.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata.py#L1-L55), [`terminal/strata_cli/cli.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/cli.py#L1-L100), and [`terminal/setup.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/setup.py#L1-L140). `setup.py` is source-checkout setup; the released Terminal `strata launch` route is a different orchestration layer.
7. **Desktop boundary:** read [`app/desktop/src-tauri/src/main.rs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/src/main.rs#L1-L72), then [`app/host/server/index.mjs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/server/index.mjs#L1-L115). Follow one startup/shutdown path and keep Rust shell ownership separate from Host/Control/engine ownership.
8. **Focused component study:** use [the component index](components/INDEX.md) to open one of the 100+ component chapters, each with an exact file ledger, selected line links, ownership notes, adjacent tests, and an exercise.

## The end-to-end inference path

```mermaid
sequenceDiagram
    participant UI as Desktop/App UI or client
    participant H as Node Host or Python API server
    participant C as Strata Control / CLI plan
    participant E as Resident engine process
    participant G as GPU/CPU/memory paths
    UI->>H: request, launch or status action
    H->>C: resolve model, component and process ownership
    C-->>H: local model/engine configuration
    H->>E: normalized prompt IDs, sampling, cancellation
    E->>G: prefill, routed experts, KV and decode kernels
    G-->>E: logits / state for token selection and verification
    E-->>H: token stream and engine status
    H-->>UI: API response, SSE events or UI state
```

The exact function and wire boundaries are implementation-specific. For study, do not skip the client adapter, stop/cancel contract, subprocess ownership, memory planner, or accepted-token state update. The sequence diagram is a conceptual map; confirm each actual edge in the linked source.

## Architecture layers and where to study them

| Layer | Start here | Next concepts |
|---|---|---|
| Product/build boundary | [`engine/CMakeLists.txt`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/CMakeLists.txt#L1-L42), [`app/desktop/src-tauri/src/main.rs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/src/main.rs#L1-L72) | backend selection; bundled Node/Control/engine; target ownership |
| Artifact ingestion | [`engine/src/artifact/gguf_reader.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader.cpp#L1-L28), `terminal/tools/strata_gguf.py` | GGUF metadata, shard layout, model-family geometry, SHA/file validation |
| Hardware planning | [`engine/src/plan/plan_main.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/plan/plan_main.cpp#L1-L34), `terminal/strata_control/gpu_fit.py` | free VRAM, dense/state/KV costs, expert cache budget, fit estimate vs runtime measurement |
| Runtime initialization | [`engine/src/core/device_main.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/core/device_main.cpp#L1-L45), [`engine/src/core/load_main.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/core/load_main.cpp#L1-L45) | device arch, arena allocation, pinned pages, load throughput, early refusal |
| Generation | [`engine/src/program/generate.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/generate.cpp#L3660-L3685) | prompt prefill; CPU/GPU expert overlap; router/kernel dispatch; KV; sampling |
| Draft and verify | [`engine/src/spec/controller.cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/spec/controller.cpp#L1-L55), `engine/src/core/mtp.cpp` | draft source selection, admission, token verification, accepted prefix and state |
| API server | [`terminal/serve/server.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server.py#L1-L70) | OpenAI/Anthropic shape conversion, queueing, session reuse, streaming, image/MCP adapters |
| Terminal/control plane | [`terminal/strata.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata.py#L1-L55), [`terminal/strata_cli/launch/runner.py`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/runner.py#L1-L50) | command handover, install plan, engine download/update, process status, connection adapters |
| App Host | [`app/host/server/index.mjs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/server/index.mjs#L1-L115) | local endpoints, engine lifecycle, model library, chat/task persistence, monitor events |
| Desktop shell | [`app/desktop/src-tauri/src/main.rs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/src/main.rs#L1-L72) | resource discovery, origin trust, window lifecycle, child cleanup, updater/recovery |

## Backend mental model

- **CUDA/HIP:** the main engine build compiles common runtime plus backend code selected by CMake. Shared architecture policy does not mean every kernel exists for both backends or has equivalent evidence.
- **SYCL:** a separate build subtree with its own include/source/serve tools and porting assets. Read `engine/sycl/CMakeLists.txt` and its setup script before assuming root CMake includes it as a normal backend.
- **Metal:** a separate Apple-oriented source/build path with its own kernels and tests. Follow the macOS setup and engine launch path, not CUDA target assumptions.
- **CPU:** host-side expert/math implementations are first-class runtime partners. CPU ISA detection and thread/pool policies affect the hybrid path.

The guide index has separate pages for backend build, implementation, interface, tests, and porting artifacts. A backend page’s path ledger identifies ownership; compatibility still needs the project’s backend-specific validation and environment.

## Tests, benchmarks, and contribution map

- Engine unit, parity, and CMake-integrated targets are enumerated under the engine build/test component pages. `engine/src/**` parity programs and `engine/tests/**` are not interchangeable: some are standalone probes/benchmarks, others are registered tests. Check CMake registration before naming a runnable test.
- Terminal server tests under `terminal/serve/test_*.py` cover API, lifecycle, parser, image, and state behavior; `terminal/tests/` covers CLI/control/model families. App Host tests are under `app/host/tests` and use `npm test` when contributors choose to run them. No tests/builds were run for this documentation work.
- Benchmark data under `docs/bench-results/` is indexed as date/run collections. Interpret a result only with its report, exact engine/model/settings/hardware, and the current [`docs/BENCHMARK_PROTOCOL.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/BENCHMARK_PROTOCOL.md). Archived logs and copied fixture programs are not source behavior guarantees.
- Before a contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`.github/CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md): scope agreement for substantial changes; area-prefixed titles; one issue per PR; backend builds for touched code; real measurements for speed/default claims; explicit passed/failed/not-run evidence.

## How to use the component chapters

Each page under [`components/`](components/INDEX.md) provides a bounded subsystem introduction, a complete once-only ledger of the paths assigned to it, line-linked key declarations, a reading order, tests/evidence pointers, and an exercise. The ledger catches omitted files, but it is not proof that every function, fixture byte, generated file, or vendor implementation has been fully described. For third-party snapshots, read the recorded license/provenance and use upstream’s own architecture material before attributing behavior to Strata. For benchmark archives, treat the directory/page as a report collection and inspect the individual environment record.

## Suggested learning sequence

1. Product/build/ownership boundaries → model artifacts → memory planner.
2. Device startup and weights → expert residency and KV state.
3. Generation driver → kernels/prefill → speculative decode.
4. Python request API and engine protocol → Terminal launch/control.
5. Node Host and agent loop → Tauri process carrier.
6. Backend-specific trees → tests/parity → benchmark evidence and first contribution.

**Contribution-ready exercise:** pick a narrowly scoped issue, draw the current call path, list invariants and tests, then identify the smallest regression check and every backend affected. Keep claims from static reading labeled as inference until reproduced; do not turn this guide into an unverified bug report or performance claim.
