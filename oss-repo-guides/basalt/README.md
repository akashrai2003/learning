# Basalt repository study guide

This guide maps the Basalt local inference engine from model selection and memory planning through CUDA execution, persistent serving, and HTTP APIs. Use the component pages for exact file and symbol entry points, then return here to connect them into a full request trace.

## Snapshot and scope

| Item | Value |
|---|---|
| Checkout | [`Desktop/OSS/basalt`](../../../OSS/basalt) |
| Revision | [`e284ecf934c622ba1c358f820cf3c6dba272a3b5`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) |
| Tracked paths | 1,750 at this revision |
| Main code | C++/CUDA engine and model adapters, Python HTTP server, tests and developer tools |
| Primary target | NVIDIA Blackwell (`sm_120`), Linux and Windows x64 |
| Provenance | Basalt credits Strata, llama.cpp/GGML and other dependencies; their source has separate provenance |

Read [`AGENTS.md`](../../../OSS/basalt/AGENTS.md) and [`CONTRIBUTING.md`](../../../OSS/basalt/CONTRIBUTING.md) before proposing changes. Basalt's contribution rules call for one fast path, decode protection when prefill changes, kernel parity at real model geometry, microbench and end-to-end evidence, and quality checks when numerics change. This guide did not build or run tests, benchmarks, or model loads.

## System map

The Python server validates HTTP requests and keeps a `ProcessEngine` child alive. It sends token-oriented commands over a local line protocol. C++ owns tokenization, prompt state, decode, sampling and architecture-specific execution. `ModelAdapter` connects shared loading and serving to a model's pack, weights, session and kernels.

```mermaid
flowchart LR
  Client[OpenAI / Anthropic client] --> API[Python API and router]
  API --> Service[Service: prompts, admission, streaming]
  Service --> Process[ProcessEngine: resident child and protocol]
  Process --> Runtime[C++ Runtime command loop]
  Runtime --> Request[Request phases and slots]
  Request --> Adapter[ModelAdapter and LoadedModel]
  Adapter --> Core[Shared file loading, memory, graph and transfer]
  Adapter --> Model[Model pack, session and architecture code]
  Model --> Kernels[CUDA and host helpers]
  Kernels --> Tokens[Logits, sampling and token IDs]
  Tokens --> Process
  Process --> Service
  Service --> API
```

## Read in dependency order

| Step | Responsibility | Start here |
|---|---|---|
| 1. Bound the target | Build gates, supported GPUs, contribution rules | [`CONTRIBUTING.md`](../../../OSS/basalt/CONTRIBUTING.md), [`cmake/models.cmake`](../../../OSS/basalt/cmake/models.cmake), [build guide](../../../OSS/basalt/docs/building.md) |
| 2. Select a model | Read GGUF architecture and find a compiled adapter | [`registry.cpp`](../../../OSS/basalt/src/model/registry.cpp#L73-L88), [`builtin.cpp`](../../../OSS/basalt/src/models/builtin.cpp#L7-L20), [shared model component](components/src-model.md) |
| 3. Plan and load | Plan file ranges and memory, place bytes, attach weights and sessions | [`adapter.hpp`](../../../OSS/basalt/include/basalt/model/adapter.hpp#L315-L380), [`start.cpp`](../../../OSS/basalt/src/model/start.cpp#L15-L60), [core components](components/INDEX.md) |
| 4. Trace a request | Persistent protocol dispatch, request phases, conversation and slot state | [`commands.cpp`](../../../OSS/basalt/src/program/serve/commands.cpp#L62-L150), [`request.cpp`](../../../OSS/basalt/src/program/serve/request.cpp#L6-L31), [serving architecture](../../../OSS/basalt/docs/architecture/serving.md) |
| 5. Follow model execution | Session state, prefill/decode paths and model-owned behavior | [dense stack](components/src-dense.md), [Qwen4Exp components](components/src-models-qwen4exp.md), [adding a model](../../../OSS/basalt/docs/architecture/adding-a-model.md) |
| 6. Cross into a kernel | Dispatch, packed layout, launch parameters, parity and performance | [CUDA kernels](components/src-kernels-cuda.md), [kernel interfaces](components/include-basalt-kernels.md), [kernel tests](components/tests-kernels.md) |
| 7. Return through HTTP | Process protocol, response stream, model routing and error mapping | [`ProcessEngine`](../../../OSS/basalt/serve/engine/process.py#L204-L240), [`Service`](../../../OSS/basalt/serve/service.py#L79-L160), [`Router`](../../../OSS/basalt/serve/router.py#L51-L140), [server components](components/INDEX.md) |

## Trace A: HTTP request to a generated token

1. [`server.py`](../../../OSS/basalt/serve/server.py#L366-L470) resolves CLI/config and checks the model/GPU settings before loading. Endpoint modules validate public requests; [`handler.py`](../../../OSS/basalt/serve/handler.py#L1121-L1185) dispatches each route.
2. [`Service`](../../../OSS/basalt/serve/service.py#L79-L160) owns template, tokenizer, dialect, request state and metrics. It prepares prompt data and sampling/grammar constraints.
3. [`ProcessEngine`](../../../OSS/basalt/serve/engine/process.py#L204-L240) keeps the native process resident and maps protocol rows to request calls. It consumes engine facts, token output, completion and error messages.
4. [`Runtime::dispatch`](../../../OSS/basalt/src/program/serve/commands.cpp#L62-L150) accepts protocol commands between decode windows. [`Request::execute`](../../../OSS/basalt/src/program/serve/request.cpp#L6-L31) runs parse → prompt preparation → conversation restore → prefill → decode → completion.
5. The model session executes shared or architecture-specific work. Output token IDs and finish metadata return through the same protocol; the service detokenizes and streams the response.

At every boundary, record the payload, state owner, cancellation behavior and error mapping. The server owns HTTP JSON/SSE; the engine owns model behavior and token production.

## Trace B: model file to an executable session

1. The GGUF reader extracts metadata and tensor ranges. [`adapter_for`](../../../OSS/basalt/src/model/registry.cpp#L73-L88) resolves `general.architecture` to a compiled adapter and validates it.
2. [`ModelAdapter::start`](../../../OSS/basalt/src/model/start.cpp#L15-L60) calls the model's planning hook, places declared file ranges, then attaches after bytes arrive. The model plans size-dependent memory; shared core code performs the reads and transfers.
3. The adapter produces a loaded model and sessions. The shared server owns request and slot control; a model session owns its sequence, KV and recurrent tensors.
4. A session launches shared or model-specific kernels. Trace quantized input layout, temporary buffers, accumulation format, stream, state commit point, logits and sampling.

For one architecture, read its `adapter.cpp`, `pack.cpp`, `model.cpp`, `session.cpp`, corresponding headers and nearest tests as one component family.

## Compare component families

- Shared contracts and runtime: `include/basalt/model/`, `src/model/`, `include/basalt/core/`, `src/core/`, and `src/program/serve/`.
- Architecture-owned execution: `src/models/<arch>/`, `include/basalt/models/<arch>/`, and matching model tests.
- Shared dense path versus MoE paths: `src/dense/` centralizes the dense Qwen-family stack; MoE architectures own their pack/session/kernel specializations and may use CPU/RAM/peer expert tiers.
- HTTP versus inference protocol: `serve/api/` and `handler.py` speak HTTP; `serve/engine/process.py` translates the local process protocol; C++ `src/program/serve/` owns persistent inference state.
- Kernel implementation versus evidence: `.cu` and CPU helpers implement math; parity checks correctness; microbench, end-to-end benchmark and quality suite answer separate performance/numerical questions.

## Component library

The [component index](components/INDEX.md) assigns all 1,750 tracked paths across 140 component pages. Each page links every file to a useful source line when one exists, gives symbol cues, states the component boundary, and provides study questions. Tests, docs, configuration, tools, fixtures and provenance-sensitive resources are included alongside implementation code.

A file ledger is a navigation and coverage layer, not a claim that every source line has already been narrated. Read the complete implementation files and trace their callers, cleanup/error paths, nearest tests and build targets. Start with `src/program/serve`, `serve/engine`, `serve`, `src/model`, `src/core`, `src/dense`, and `src/kernels/cuda`.

## Contribution study checklist

- Find the narrow owner and read its contributor instructions, callers, tests and build target.
- Keep shared code model-agnostic; keep architecture-specific geometry/state in the model directory; keep the server model-agnostic.
- For a kernel, establish real model geometry and reference outputs, then inspect parity tests, timing, `basalt-bench`, GPU placement and power limit.
- For numerical changes, compare with the BF16 base using the quality suite and report paired KLD/top-1 evidence.
- For a default change, include decode measurements and the user-facing model/config route. A build or host-only test alone does not establish runtime support.

No builds, tests, benchmarks or model loads were run for this guide.
