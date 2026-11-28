# App ui shell and navigation

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **app ui shell and navigation**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .tsx: 7. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/host/src/app/App.tsx`](../../../../OSS/Strata/app/host/src/app/App.tsx#L24-L34) | UI/Node module for App. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: loadSetup, loadSettings, AppShell. Additional declarations: [`loadSettings`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/App.tsx#L25-L28); [`AppShell`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/App.tsx#L31-L34); [`ConnectionBar`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/App.tsx#L101-L104). | [`L24–L34`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/App.tsx#L24-L34) |
| [`app/host/src/app/CommandPalette.tsx`](../../../../OSS/Strata/app/host/src/app/CommandPalette.tsx#L13-L23) | UI/Node module for Command Palette. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: Command, CommandPalette, onKeyDown. Additional declarations: [`CommandPalette`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/CommandPalette.tsx#L31-L34); [`onKeyDown`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/CommandPalette.tsx#L117-L120); [`if`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/CommandPalette.tsx#L125-L128). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/CommandPalette.tsx#L13-L23) |
| [`app/host/src/app/ContextPanel.tsx`](../../../../OSS/Strata/app/host/src/app/ContextPanel.tsx#L9-L19) | UI/Node module for Context Panel. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: ContextPanel, change. Additional declarations: [`change`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/ContextPanel.tsx#L31-L34). | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/ContextPanel.tsx#L9-L19) |
| [`app/host/src/app/SamplingDrawer.tsx`](../../../../OSS/Strata/app/host/src/app/SamplingDrawer.tsx#L7-L17) | UI/Node module for Sampling Drawer. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: SamplingDrawer, value, formatNumber. Additional declarations: [`value`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/SamplingDrawer.tsx#L24-L27); [`formatNumber`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/SamplingDrawer.tsx#L27-L30); [`problemOf`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/SamplingDrawer.tsx#L28-L31). | [`L7–L17`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/SamplingDrawer.tsx#L7-L17) |
| [`app/host/src/app/Shortcuts.tsx`](../../../../OSS/Strata/app/host/src/app/Shortcuts.tsx#L7-L17) | UI/Node module for Shortcuts. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: ShortcutsDialog, record. Additional declarations: [`record`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/Shortcuts.tsx#L12-L15). | [`L7–L17`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/Shortcuts.tsx#L7-L17) |
| [`app/host/src/app/Sidebar.tsx`](../../../../OSS/Strata/app/host/src/app/Sidebar.tsx#L26-L36) | UI/Node module for Sidebar. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: Sidebar, closeSearch, openMenu. Additional declarations: [`closeSearch`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/Sidebar.tsx#L57-L60); [`openMenu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/Sidebar.tsx#L92-L95); [`closeMenu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/Sidebar.tsx#L93-L96). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/Sidebar.tsx#L26-L36) |
| [`app/host/src/app/TaskTree.tsx`](../../../../OSS/Strata/app/host/src/app/TaskTree.tsx#L10-L20) | UI/Node module for Task Tree. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: TaskLeaf, TaskTree, refresh. Additional declarations: [`TaskTree`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/TaskTree.tsx#L13-L16); [`refresh`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/TaskTree.tsx#L25-L28); [`deleteTask`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/TaskTree.tsx#L49-L52). | [`L10–L20`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/app/TaskTree.tsx#L10-L20) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
