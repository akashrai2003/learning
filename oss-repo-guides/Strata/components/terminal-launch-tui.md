# Terminal launch tui

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal launch tui**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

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

- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)
- [Launch model library and persistent selection state](./terminal-launch-model-library-and-state.md)
- [Launch command planning and process runner](./terminal-launch-command-and-runner.md)
- [Python API server and engine process boundary](./terminal-http-server-and-engine-boundary.md)
- [Terminal cli client connections](./terminal-cli-client-connections.md)
- [Terminal command entry and dispatch](./terminal-cli-entry-and-command-router.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/strata_cli/launch/app.py`](../../../../OSS/Strata/terminal/strata_cli/launch/app.py#L34-L44) | Python module/tool for app. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The strata launch application: the screens in order, the run, and the hand-over to the monitor. Key declarations: Ctx, probe_now, is_offline. Additional declarations: [`probe_now`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/app.py#L65-L68); [`is_offline`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/app.py#L79-L82); [`check_offline`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/app.py#L89-L92). | [`L34–L44`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/app.py#L34-L44) |
| [`terminal/strata_cli/launch/screens.py`](../../../../OSS/Strata/terminal/strata_cli/launch/screens.py#L30-L40) | Python module/tool for screens. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The screens of strata launch: the saved-preset start screen, the nine setup steps, the confirm pop-up and the progress screen. Key declarations: row_key, middle_shorten, stage_bar_width. Additional declarations: [`middle_shorten`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/screens.py#L43-L46); [`stage_bar_width`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/screens.py#L67-L70); [`tuned_sentence`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/screens.py#L78-L81). | [`L30–L40`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/screens.py#L30-L40) |
| [`terminal/strata_cli/launch/widgets.py`](../../../../OSS/Strata/terminal/strata_cli/launch/widgets.py#L24-L34) | Python module/tool for widgets. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The look of the launch screens: the monitor's colours, rules and key hints, and the one list widget they share. Key declarations: Palette, unicode_ok, Glyphs. Additional declarations: [`unicode_ok`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/widgets.py#L43-L46); [`Glyphs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/widgets.py#L60-L63); [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/widgets.py#L61-L64). | [`L24–L34`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launch/widgets.py#L24-L34) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
