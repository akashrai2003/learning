# Terminal command entry and dispatch

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

Terminal command entry and dispatch

`strata.py` keeps import-time work minimal, handles install handover and package preflight, then delegates to `strata_cli.cli`. The CLI is the stable command interface; command-specific launch/setup/monitor modules own behavior. This split allows status/monitor commands to remain lightweight.

**File mix:** .py: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Launch model library and persistent selection state](./terminal-launch-model-library-and-state.md)
- [Python API server and engine process boundary](./terminal-http-server-and-engine-boundary.md)
- [Control package installation, updates, and child-process lifecycle](./terminal-control-components-and-process-lifecycle.md)
- [Terminal cli client connections](./terminal-cli-client-connections.md)
- [Server lifecycle, monitoring, and recovery](./terminal-server-monitoring-and-lifecycle.md)
- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/strata.py`](../../../../OSS/Strata/terminal/strata.py#L19-L29) | Python module/tool for strata. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Strata's small, dependency-free terminal entry point. Key declarations: _preflight. | [`L19–L29`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata.py#L19-L29) |
| [`terminal/strata_cli/__init__.py`](../../../../OSS/Strata/terminal/strata_cli/__init__.py#L18-L28) | Python module/tool for init. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Terminal clients for the shared Strata server. Key declarations: version. | [`L18–L28`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/__init__.py#L18-L28) |
| [`terminal/strata_cli/cli.py`](../../../../OSS/Strata/terminal/strata_cli/cli.py#L30-L40) | Python module/tool for cli. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Shared terminal command grammar and stable exit codes. Key declarations: _VersionAction, __call__, _StrataParser. Additional declarations: [`__call__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/cli.py#L34-L37); [`_StrataParser`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/cli.py#L40-L43); [`error`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/cli.py#L45-L48). | [`L30–L40`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/cli.py#L30-L40) |
| [`terminal/strata_cli/handover.py`](../../../../OSS/Strata/terminal/strata_cli/handover.py#L27-L37) | Python module/tool for handover. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Hand the Terminal over to a newer Control that strata update installed. Key declarations: running_from_checkout, components_dir, version_key. Additional declarations: [`components_dir`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/handover.py#L34-L37); [`version_key`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/handover.py#L45-L48); [`_pre_rank`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/handover.py#L54-L57). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/handover.py#L27-L37) |

## Study exercise

Trace argv from the script entry to the dispatch function and one subcommand; note which dependency imports are delayed.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
