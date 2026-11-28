# Terminal server request and runtime support

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 9 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal server request and runtime support**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 7, .json: 2. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)
- [Python API server and engine process boundary](./terminal-http-server-and-engine-boundary.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/__init__.py`](../../../../OSS/Strata/terminal/serve/__init__.py#L4-L6) | Python module/tool for init. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve - plan v0.3 P8: the API layer (text in, token ids to the engine, text deltas out). | [`L4–L6`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/__init__.py#L4-L6) |
| [`terminal/serve/chat_golden.json`](../../../../OSS/Strata/terminal/serve/chat_golden.json#L1-L11) | Configuration/build metadata for chat golden. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/chat_golden.json#L1-L11) |
| [`terminal/serve/commit_limit.py`](../../../../OSS/Strata/terminal/serve/commit_limit.py#L18-L28) | Python module/tool for commit limit. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve/commit_limit.py - the engine's Windows commit-limit warning (#1607), as a fact the Monitor and the app can read. Key declarations: commit_warning. | [`L18–L28`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/commit_limit.py#L18-L28) |
| [`terminal/serve/fixtures/fake_sd_cli.py`](../../../../OSS/Strata/terminal/serve/fixtures/fake_sd_cli.py#L15-L25) | Python module/tool for fake sd cli. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: A stand-in for stable-diffusion.cpp's sd-cli (serve/test_images.py): reads the arguments serve/images.py passes and writes one small PNG per image whose pixels encode the seed, siz. Key declarations: png, chunk, rgba_png. Additional declarations: [`chunk`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/fixtures/fake_sd_cli.py#L19-L22); [`rgba_png`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/fixtures/fake_sd_cli.py#L29-L32); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/fixtures/fake_sd_cli.py#L45-L48). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/fixtures/fake_sd_cli.py#L15-L25) |
| [`terminal/serve/fixtures/rcall_specimens.json`](../../../../OSS/Strata/terminal/serve/fixtures/rcall_specimens.json#L1-L11) | Configuration/build metadata for rcall specimens. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/fixtures/rcall_specimens.json#L1-L11) |
| [`terminal/serve/lastrun.py`](../../../../OSS/Strata/terminal/serve/lastrun.py#L31-L41) | Python module/tool for lastrun. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Say, at the next start, what happened to the last one (0.2.16 retest P4b, Linux). Key declarations: wants, marker_path, _token. Additional declarations: [`marker_path`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/lastrun.py#L42-L45); [`_token`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/lastrun.py#L50-L53); [`_gone`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/lastrun.py#L58-L61). | [`L31–L41`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/lastrun.py#L31-L41) |
| [`terminal/serve/nonblocking_out.py`](../../../../OSS/Strata/terminal/serve/nonblocking_out.py#L20-L30) | Python module/tool for nonblocking out. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: #4479 / #2481: the server's console output must not hold a request. Key declarations: NonBlockingOut, __init__, write. Additional declarations: [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/nonblocking_out.py#L21-L24); [`write`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/nonblocking_out.py#L35-L38); [`flush`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/nonblocking_out.py#L53-L56). | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/nonblocking_out.py#L20-L30) |
| [`terminal/serve/split.py`](../../../../OSS/Strata/terminal/serve/split.py#L50-L60) | Python module/tool for split. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Split serving: one engine reads the prompt, another makes the answer (issue #4000, idea and manual setup by @MarcoTool). Key declarations: SplitConfigError, split_spec, check_cfg. Additional declarations: [`split_spec`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/split.py#L54-L57); [`check_cfg`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/split.py#L96-L99); [`_suffixed`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/split.py#L112-L115). | [`L50–L60`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/split.py#L50-L60) |
| [`terminal/serve/winjob.py`](../../../../OSS/Strata/terminal/serve/winjob.py#L27-L37) | Python module/tool for winjob. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve/winjob.py - on Windows, tie the processes Strata starts to the server's own lifetime. Key declarations: _IoCounters, _BasicLimits, _ExtendedLimits. Additional declarations: [`_BasicLimits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/winjob.py#L32-L35); [`_ExtendedLimits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/winjob.py#L39-L42); [`_make_job`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/winjob.py#L53-L56). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/winjob.py#L27-L37) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../../../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md)

### Combined weekly plans
- [Week 23: Cache allocation and serving schedules](../../../weeks/week-23.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 25: A production runtime: vLLM as the default](../../../weeks/week-25.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
