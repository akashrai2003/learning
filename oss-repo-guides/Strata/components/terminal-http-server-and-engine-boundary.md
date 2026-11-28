# Python API server and engine process boundary

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

Python API server and engine process boundary

`serve.server` hosts the OpenAI/Anthropic-compatible HTTP APIs and composes request validation, queueing, model/vision/MCP helpers, and engine adapters. `Engine.generate` is the key boundary: request code supplies token IDs and sampling, while a resident engine returns token IDs. The mock adapter makes protocol paths testable without a GPU; the real adapter owns a child engine process.

**File mix:** .py: 3. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [OpenAI and Anthropic API adapters](./terminal-http-api-protocol-adapters.md)
- [Request validation, token accounting, and output framing](./terminal-server-request-and-token-semantics.md)
- [Server conversation reuse and engine slot state](./terminal-server-conversation-and-cache.md)
- [Test server api contracts](./test-server-api-contracts.md)
- [Test server engine lifecycle and monitoring](./test-server-engine-lifecycle-and-monitoring.md)
- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)
- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)
- [Server tool, MCP, model dialect, and structured-output behavior](./terminal-server-protocols-and-tools.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/server.py`](../../../../OSS/Strata/terminal/serve/server.py#L364-L374) | Python module/tool for server. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve/server.py - plan v0.3 P8: OpenAI and Anthropic endpoints over any engine that maps token ids to tokens. Key declarations: popen, end_leftover_engines, combined_embeddings_path. Additional declarations: [`end_leftover_engines`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server.py#L387-L390); [`combined_embeddings_path`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server.py#L411-L414); [`ReadyDeadline`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server.py#L472-L475). | [`L364–L374`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server.py#L364-L374) |
| [`terminal/serve/server_parts/__init__.py`](../../../../OSS/Strata/terminal/serve/server_parts/__init__.py#L1) | Python module/tool for init. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Parts moved unchanged out of serve/server.py (file split, cleanup step 5). | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/__init__.py#L1) |
| [`terminal/serve/server_parts/engines.py`](../../../../OSS/Strata/terminal/serve/server_parts/engines.py#L25-L35) | Python module/tool for engines. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the engines part. Key declarations: Engine, generate, EngineDied. Additional declarations: [`generate`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/engines.py#L27-L30); [`EngineDied`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/engines.py#L30-L33); [`EngineClosing`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/engines.py#L35-L38). | [`L25–L35`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/engines.py#L25-L35) |

## Study exercise

Trace one non-streaming OpenAI request from HTTP handler to engine adapter and back; repeat for the first SSE chunk and cancellation.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
