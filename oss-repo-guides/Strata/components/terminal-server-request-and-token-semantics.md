# Request validation, token accounting, and output framing

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

Request validation, token accounting, and output framing

Shared server code defines stop-string handling, detokenization, prompt/output token accounting, reasoning wrappers, context-fit constraints, and reusable low-level constants. These rules affect both protocols, so changing one can alter multiple API behaviors. The focused tests are the clearest executable contract.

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

- [Terminal server web ui](./terminal-server-web-ui.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/server_parts/base.py`](../../../../OSS/Strata/terminal/serve/server_parts/base.py#L21-L31) | Python module/tool for base. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the head part. Key declarations: rttime_limit_note, listen_problem, write_temporary. Additional declarations: [`listen_problem`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/base.py#L42-L45); [`write_temporary`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/base.py#L65-L68); [`fit_floor`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/base.py#L118-L121). | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/base.py#L21-L31) |
| [`terminal/serve/server_parts/core.py`](../../../../OSS/Strata/terminal/serve/server_parts/core.py#L13-L23) | Python module/tool for core. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the core part. Key declarations: Detokenizer, __init__, pending. Additional declarations: [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/core.py#L20-L23); [`pending`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/core.py#L24-L27); [`push`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/core.py#L30-L33). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/core.py#L13-L23) |
| [`terminal/serve/server_parts/end_tokens.py`](../../../../OSS/Strata/terminal/serve/server_parts/end_tokens.py#L9-L19) | Python module/tool for end tokens. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Moved unchanged out of serve/server.py (file split, cleanup step 5): the end tokens part. Key declarations: end_token_ids. | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/server_parts/end_tokens.py#L9-L19) |

## Study exercise

Trace a stop sequence split across token chunks and a request whose `max_tokens` exceeds remaining context.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
