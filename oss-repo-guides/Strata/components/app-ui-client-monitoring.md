# App ui client monitoring

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **app ui client monitoring**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .ts: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [App ui client platform and localization](./app-ui-client-platform-and-localization.md)
- [App ui client utilities](./app-ui-client-utilities.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/host/src/lib/attention.ts`](../../../../OSS/Strata/app/host/src/lib/attention.ts#L18-L28) | UI/Node module for attention. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Telling the person that Strata needs them or has finished (#3586, #3477). Key declarations: DoneContext, shouldPlayDone, playDoneSound. Additional declarations: [`shouldPlayDone`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/attention.ts#L21-L24); [`playDoneSound`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/attention.ts#L29-L32); [`workFinished`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/attention.ts#L43-L46). | [`L18–L28`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/attention.ts#L18-L28) |
| [`app/host/src/lib/live-status.ts`](../../../../OSS/Strata/app/host/src/lib/live-status.ts#L9-L19) | UI/Node module for live status. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: StatusFrame, emit, applyStatusFrame. Additional declarations: [`emit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/live-status.ts#L23-L26); [`applyStatusFrame`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/live-status.ts#L26-L29); [`clearStatus`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/live-status.ts#L43-L46). | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/live-status.ts#L9-L19) |
| [`app/host/src/lib/monitor-chart.ts`](../../../../OSS/Strata/app/host/src/lib/monitor-chart.ts#L2-L12) | UI/Node module for monitor chart. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: The original dashboard's 100×32 spark: y=30−value/top×26, 12% area, 1.6px stroke. Key declarations: referencePaths. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/monitor-chart.ts#L2-L12) |
| [`app/host/src/lib/monitor-summary.ts`](../../../../OSS/Strata/app/host/src/lib/monitor-summary.ts#L8-L16) | UI/Node module for monitor summary. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: requestSummary. | [`L8–L16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/lib/monitor-summary.ts#L8-L16) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
