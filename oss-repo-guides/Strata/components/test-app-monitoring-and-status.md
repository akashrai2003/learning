# Test app monitoring and status

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **test app monitoring and status**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .mjs: 7. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/host/tests/fixtures/monitor-host.mjs`](../../../../OSS/Strata/app/host/tests/fixtures/monitor-host.mjs#L9-L19) | Test/probe/fixture for monitor host. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Disposable Monitor UI fixtures. GET-only API; the user's host and saved state are untouched. Key declarations: monitor, captureScenario, filterReadings. Additional declarations: [`captureScenario`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/fixtures/monitor-host.mjs#L37-L40); [`filterReadings`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/fixtures/monitor-host.mjs#L43-L46). | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/fixtures/monitor-host.mjs#L9-L19) |
| [`app/host/tests/live-status-activity.test.mjs`](../../../../OSS/Strata/app/host/tests/live-status-activity.test.mjs#L10-L20) | Test/probe/fixture for live status activity test. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: 0.2.16 (owner): the status line under the newest message says what the model does now: thinking, waiting for it, writing the answer,. Key declarations: frame. | [`L10–L20`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/live-status-activity.test.mjs#L10-L20) |
| [`app/host/tests/monitor-dashboard.test.mjs`](../../../../OSS/Strata/app/host/tests/monitor-dashboard.test.mjs#L10-L20) | Test/probe/fixture for monitor dashboard test. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Key declarations: gpu, reading, make. Additional declarations: [`reading`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-dashboard.test.mjs#L11-L14); [`make`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-dashboard.test.mjs#L42-L45); [`row`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-dashboard.test.mjs#L51-L54). | [`L10–L20`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-dashboard.test.mjs#L10-L20) |
| [`app/host/tests/monitor-host-sensors.test.mjs`](../../../../OSS/Strata/app/host/tests/monitor-host-sensors.test.mjs#L1-L11) | Test/probe/fixture for monitor host sensors test. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-host-sensors.test.mjs#L1-L11) |
| [`app/host/tests/monitor-vram-total.test.mjs`](../../../../OSS/Strata/app/host/tests/monitor-vram-total.test.mjs#L7-L17) | Test/probe/fixture for monitor vram total test. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Visual walkthrough (GUI-VIS-1117, finding 8): the Monitor read "VRAM 88.1 / 64 GB" on a Strix Halo (96 GB carve-out, the Windows probe said 64): a reading above its own total. Key declarations: src, reading. Additional declarations: [`reading`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-vram-total.test.mjs#L12-L15). | [`L7–L17`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/monitor-vram-total.test.mjs#L7-L17) |
| [`app/host/tests/native-monitor-projection.test.mjs`](../../../../OSS/Strata/app/host/tests/native-monitor-projection.test.mjs#L1-L11) | Test/probe/fixture for native monitor projection test. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/native-monitor-projection.test.mjs#L1-L11) |
| [`app/host/tests/pictures-status.test.mjs`](../../../../OSS/Strata/app/host/tests/pictures-status.test.mjs#L11-L21) | Test/probe/fixture for pictures status test. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: One answer for "can this model take a picture?" (src/lib/pictures.ts): the composer and Send agree, pictures are on by default. Key declarations: native, api. Additional declarations: [`api`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/pictures-status.test.mjs#L15-L18). | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tests/pictures-status.test.mjs#L11-L21) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
