# Tools packaging terminal distribution

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **tools packaging terminal distribution**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 4, .ps1: 1, .sh: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`tools/packaging/install.ps1`](../../../../OSS/Strata/tools/packaging/install.ps1#L24-L34) | Supporting file for install. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. Key declarations: Die, Fetch, Add. Additional declarations: [`Fetch`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/install.ps1#L37-L40); [`Add`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/install.ps1#L77-L80). | [`L24–L34`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/install.ps1#L24-L34) |
| [`tools/packaging/install.sh`](../../../../OSS/Strata/tools/packaging/install.sh#L2-L12) | Supporting file for install. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/install.sh#L2-L12) |
| [`tools/packaging/lock_wheels.py`](../../../../OSS/Strata/tools/packaging/lock_wheels.py#L50-L60) | Python module/tool for wheels. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Write the hash-pinned runtime lock of one terminal target. Key declarations: lock_path, sha256, norm. Additional declarations: [`sha256`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/lock_wheels.py#L54-L57); [`norm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/lock_wheels.py#L62-L65); [`_dropped_for_target`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/lock_wheels.py#L66-L69). | [`L50–L60`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/lock_wheels.py#L50-L60) |
| [`tools/packaging/monitor_bundle.py`](../../../../OSS/Strata/tools/packaging/monitor_bundle.py#L53-L63) | Python module/tool for monitor bundle. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Build and manage the thin, read-only Strata monitor zipapp. Key declarations: digest, manifest_path, build. Additional declarations: [`manifest_path`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/monitor_bundle.py#L57-L60); [`build`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/monitor_bundle.py#L61-L64); [`verify`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/monitor_bundle.py#L98-L101). | [`L53–L63`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/monitor_bundle.py#L53-L63) |
| [`tools/packaging/package_terminal.py`](../../../../OSS/Strata/tools/packaging/package_terminal.py#L146-L156) | Python module/tool for package terminal. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Build the self-contained Strata Terminal distribution for Windows x64, Linux x86_64, Linux aarch64 (the DGX Spark) or macOS arm64. Key declarations: run_probe, host_target, sha256. Additional declarations: [`host_target`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/package_terminal.py#L159-L162); [`sha256`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/package_terminal.py#L172-L175); [`fetch_python`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/package_terminal.py#L180-L183). | [`L146–L156`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/package_terminal.py#L146-L156) |
| [`tools/packaging/smoke_terminal.py`](../../../../OSS/Strata/tools/packaging/smoke_terminal.py#L37-L47) | Python module/tool for smoke terminal. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Smoke-test a terminal archive in a clean environment. Key declarations: free_port, extract, clean_env. Additional declarations: [`extract`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/smoke_terminal.py#L43-L46); [`clean_env`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/smoke_terminal.py#L56-L59); [`launcher`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/smoke_terminal.py#L84-L87). | [`L37–L47`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/smoke_terminal.py#L37-L47) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
