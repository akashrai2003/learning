# Terminal cli command support

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal cli command support**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 7. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Control package installation, updates, and child-process lifecycle](./terminal-control-components-and-process-lifecycle.md)
- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)
- [Terminal command entry and dispatch](./terminal-cli-entry-and-command-router.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/strata_cli/completion.py`](../../../../OSS/Strata/terminal/strata_cli/completion.py#L14-L24) | Python module/tool for completion. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: strata complete: a tab-completion script for bash, zsh and fish (#6086). Key declarations: Node, __init__, walk. Additional declarations: [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/completion.py#L17-L20); [`walk`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/completion.py#L23-L26); [`_paths`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/completion.py#L41-L44). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/completion.py#L14-L24) |
| [`terminal/strata_cli/drafting_cmd.py`](../../../../OSS/Strata/terminal/strata_cli/drafting_cmd.py#L19-L29) | Python module/tool for drafting cmd. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: `strata drafting plan\|fetch: the DFlash2 drafter file (strata_control/drafting_fetch.py). Key declarations: add_parser, _hardware, _split_expected. Additional declarations: [`_hardware`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/drafting_cmd.py#L41-L44); [`_split_expected`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/drafting_cmd.py#L45-L48); [`_planned_model_name`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/drafting_cmd.py#L64-L67). | [`L19–L29`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/drafting_cmd.py#L19-L29) |
| [`terminal/strata_cli/launcher_heal.py`](../../../../OSS/Strata/terminal/strata_cli/launcher_heal.py#L24-L34) | Python module/tool for launcher heal. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Heal an old Windows install whose PATH folder still holds a strata.ps1 (0.2.14, 0.2.15 and earlier). Key declarations: installed_bin, stale_launchers, heal. Additional declarations: [`stale_launchers`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launcher_heal.py#L30-L33); [`heal`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launcher_heal.py#L55-L58). | [`L24–L34`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/launcher_heal.py#L24-L34) |
| [`terminal/strata_cli/noinput.py`](../../../../OSS/Strata/terminal/strata_cli/noinput.py#L16-L24) | Python module/tool for noinput. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Is anybody there to answer a question?. Key declarations: stdin_is_no_keyboard. | [`L16–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/noinput.py#L16-L24) |
| [`terminal/strata_cli/ram_budget_move.py`](../../../../OSS/Strata/terminal/strata_cli/ram_budget_move.py#L23-L33) | Python module/tool for ram budget move. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Move the RAM budget setup wrote under the 0.2.16 rule (the RAM less 24 GB, 40 on 64 GB) to the 0.2.17 rule (the RAM less 17 GB, 47), once, without a setup run. Key declarations: _folders, _needs_setup, _load_setup. Additional declarations: [`_needs_setup`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/ram_budget_move.py#L28-L31); [`_load_setup`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/ram_budget_move.py#L42-L45); [`run`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/ram_budget_move.py#L55-L58). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/ram_budget_move.py#L23-L33) |
| [`terminal/strata_cli/split_cmd.py`](../../../../OSS/Strata/terminal/strata_cli/split_cmd.py#L16-L26) | Python module/tool for split cmd. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: `strata split-engine apply: the all-cards split engine for a run config the app wrote (the Terminal does the same inside strata launch). Key declarations: add_parser, run, fail. Additional declarations: [`run`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/split_cmd.py#L25-L28); [`fail`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/split_cmd.py#L28-L31). | [`L16–L26`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/split_cmd.py#L16-L26) |
| [`terminal/strata_cli/update_cmd.py`](../../../../OSS/Strata/terminal/strata_cli/update_cmd.py#L41-L51) | Python module/tool for update cmd. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: strata update, strata components update\|rollback: the one explicit step that downloads and installs. Key declarations: default_feed, _common, add_parsers. Additional declarations: [`_common`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/update_cmd.py#L47-L50); [`add_parsers`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/update_cmd.py#L59-L62); [`_EngineFamilies`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/update_cmd.py#L102-L105). | [`L41–L51`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/strata_cli/update_cmd.py#L41-L51) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
