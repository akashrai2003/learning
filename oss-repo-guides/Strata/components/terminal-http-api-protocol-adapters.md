# OpenAI and Anthropic API adapters

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

OpenAI and Anthropic API adapters

Protocol adapters convert client-specific request/response/event schemas into a shared Strata generation flow. Compare normalization and stop/error behavior before the shared engine call; API compatibility depends on these edge details as much as the basic text path.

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

- [Python API server and engine process boundary](./terminal-http-server-and-engine-boundary.md)
- [Server tool, MCP, model dialect, and structured-output behavior](./terminal-server-protocols-and-tools.md)
- [Test server api contracts](./test-server-api-contracts.md)
- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)
- [Request validation, token accounting, and output framing](./terminal-server-request-and-token-semantics.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/server_parts/anthropic_api.py`](../../../../OSS/Strata/terminal/serve/server_parts/anthropic_api.py#L8-L18) | Python module/tool for anthropic api. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the Anthropic part. Key declarations: anthropic_collect. | [`L8–L18`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/anthropic_api.py#L8-L18) |
| [`terminal/serve/server_parts/http_api.py`](../../../../OSS/Strata/terminal/serve/server_parts/http_api.py#L21-L31) | Python module/tool for http api. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the HTTP part. Key declarations: BadBody, __init__, anthropic_error_type. Additional declarations: [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/http_api.py#L24-L27); [`anthropic_error_type`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/http_api.py#L29-L32); [`Server`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/http_api.py#L37-L40). | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/http_api.py#L21-L31) |
| [`terminal/serve/server_parts/openai_api.py`](../../../../OSS/Strata/terminal/serve/server_parts/openai_api.py#L20-L30) | Python module/tool for openai api. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the OpenAI part. Key declarations: LPLines, __init__, LogprobEntries. Additional declarations: [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/openai_api.py#L26-L29); [`LogprobEntries`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/openai_api.py#L31-L34); [`spell`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/openai_api.py#L59-L62). | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/openai_api.py#L20-L30) |

## Study exercise

Diff the two endpoint adapters at the semantic level: messages, tool calls, reasoning, finish reasons, streaming and errors.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
