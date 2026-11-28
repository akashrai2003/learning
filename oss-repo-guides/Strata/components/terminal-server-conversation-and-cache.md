# Server conversation reuse and engine slot state

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

Server conversation reuse and engine slot state

The server routes requests to resident engine slots and maintains conversation/cache metadata so follow-up turns avoid replaying unchanged prefixes when supported. This layer must keep API-level conversation identities consistent with engine-side session/checkpoint state. Follow failure recovery and save behavior alongside the fast path.

**File mix:** .py: 3. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/appendlog.py`](../../../../OSS/Strata/terminal/serve/appendlog.py#L17-L27) | Python module/tool for appendlog. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: #5175: a log file that several child processes write to through handles of their own. Key declarations: open_append, _AppendLog, __init__. Additional declarations: [`_AppendLog`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/appendlog.py#L27-L30); [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/appendlog.py#L32-L35); [`fileno`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/appendlog.py#L36-L39). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/appendlog.py#L17-L27) |
| [`terminal/serve/cache_drop.py`](../../../../OSS/Strata/terminal/serve/cache_drop.py#L14-L24) | Python module/tool for cache drop. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Opt-in: give the model files' page cache back when the server stops (STRATA_DROP_CACHE_ON_EXIT=1). Key declarations: enabled, model_files, drop. Additional declarations: [`model_files`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/cache_drop.py#L19-L22); [`drop`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/cache_drop.py#L36-L39); [`drop_after_exit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/cache_drop.py#L57-L60). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/cache_drop.py#L14-L24) |
| [`terminal/serve/session_save_retry.py`](../../../../OSS/Strata/terminal/serve/session_save_retry.py#L17-L27) | Python module/tool for session save retry. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Bounded SAVE admission retries after opt-in engine cache reclamation. Key declarations: required_mib, available_mib, retryable. Additional declarations: [`available_mib`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/session_save_retry.py#L24-L27); [`retryable`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/session_save_retry.py#L35-L38); [`session_file`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/session_save_retry.py#L40-L43). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/session_save_retry.py#L17-L27) |

## Study exercise

Trace a follow-up request: identify the cache key, prefix comparison, engine slot choice, and invalidation on changed messages.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
