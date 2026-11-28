# Launch command planning and process runner

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

Launch command planning and process runner

This module group converts user flags into a launch plan, then installs/starts/stops/status-checks the selected local engine/model while preserving explicit family and context choices. Read plan generation before side effects, then follow runner process ownership and returned status.

**File mix:** .py: 2. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)
- [Terminal command entry and dispatch](./terminal-cli-entry-and-command-router.md)
- [Control package installation, updates, and child-process lifecycle](./terminal-control-components-and-process-lifecycle.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/strata_cli/launch/cmd.py`](../../../../OSS/Strata/terminal/strata_cli/launch/cmd.py#L36-L46) | Python module/tool for cmd. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The strata launch and strata connect commands: the flags, the plain-text (no TUI) run, and the hand-over to the TUI. Key declarations: _choice, convert, _context. Additional declarations: [`convert`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/cmd.py#L37-L40); [`_context`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/cmd.py#L47-L50); [`_port`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/cmd.py#L54-L57). | [`L36–L46`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/cmd.py#L36-L46) |
| [`terminal/strata_cli/launch/runner.py`](../../../../OSS/Strata/terminal/strata_cli/launch/runner.py#L42-L52) | Python module/tool for runner. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: What strata launch does after the choices are made: get the engine and the model, write the run config, tune, start, open access. Key declarations: install_isolation_words, version_tuple, python_failure. Additional declarations: [`version_tuple`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/runner.py#L65-L68); [`python_failure`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/runner.py#L71-L74); [`argparse_failure`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/runner.py#L83-L86). | [`L42–L52`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/runner.py#L42-L52) |

## Study exercise

Trace one `strata launch --plan` option from parsing through compatibility checks to displayed plan, then identify how execution uses that plan.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
