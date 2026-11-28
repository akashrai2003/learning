# Terminal packaging and requirements

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal packaging and requirements**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .txt: 5, .py: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/conftest.py`](../../../../OSS/Strata/terminal/conftest.py#L11-L21) | Python module/tool for conftest. Follow the module entry or named function at the linked line, then its caller and tests. Key declarations: _fresh_host_memory, forget, _no_language_of_the_box. Additional declarations: [`forget`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/conftest.py#L14-L17); [`_no_language_of_the_box`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/conftest.py#L25-L28); [`_allow`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/conftest.py#L100-L103). | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/conftest.py#L11-L21) |
| [`terminal/requirements-build.txt`](../../../../OSS/Strata/terminal/requirements-build.txt#L1-L3) | Supporting file for requirements build. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L3`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/requirements-build.txt#L1-L3) |
| [`terminal/requirements-dev.txt`](../../../../OSS/Strata/terminal/requirements-dev.txt#L1-L5) | Supporting file for requirements dev. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/requirements-dev.txt#L1-L5) |
| [`terminal/requirements-monitor.txt`](../../../../OSS/Strata/terminal/requirements-monitor.txt#L1-L2) | Supporting file for requirements monitor. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L2`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/requirements-monitor.txt#L1-L2) |
| [`terminal/requirements-nvfp4-local.txt`](../../../../OSS/Strata/terminal/requirements-nvfp4-local.txt#L1-L10) | Supporting file for requirements nvfp4 local. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L10`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/requirements-nvfp4-local.txt#L1-L10) |
| [`terminal/requirements.txt`](../../../../OSS/Strata/terminal/requirements.txt#L1-L11) | Supporting file for requirements. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/requirements.txt#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
