# Terminal tool webtest

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal tool webtest**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .mjs: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/tools/webtest/browser_test.mjs`](../../../../OSS/Strata/terminal/tools/webtest/browser_test.mjs#L11-L21) | Test/probe/fixture for browser. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Browser tests of the served web page (serve/web) in headless Chrome or Edge, against the mock server in mock.mjs. Key declarations: turn, fence, hostilePage. Additional declarations: [`fence`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/browser_test.mjs#L12-L15); [`hostilePage`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/browser_test.mjs#L15-L18); [`log`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/browser_test.mjs#L20-L23). | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/browser_test.mjs#L11-L21) |
| [`terminal/tools/webtest/lib.mjs`](../../../../OSS/Strata/terminal/tools/webtest/lib.mjs#L14-L24) | UI/Node module for lib. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Shared bits for the browser tests and the screenshot script of the served web page (serve/web): a headless Chromium,. Key declarations: chrome, launch, openPage. Additional declarations: [`launch`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/lib.mjs#L19-L22); [`openPage`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/lib.mjs#L22-L25); [`sleep`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/lib.mjs#L41-L44). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/lib.mjs#L14-L24) |
| [`terminal/tools/webtest/mock.mjs`](../../../../OSS/Strata/terminal/tools/webtest/mock.mjs#L24-L34) | UI/Node module for mock. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: A stand-in for the Strata server for tests of the served web page (serve/web): it serves the page's own files and. Key declarations: sleep, lastUser, startMock. Additional declarations: [`lastUser`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/mock.mjs#L25-L28); [`startMock`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/mock.mjs#L41-L44); [`json`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/mock.mjs#L47-L50). | [`L24–L34`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/mock.mjs#L24-L34) |
| [`terminal/tools/webtest/shots.mjs`](../../../../OSS/Strata/terminal/tools/webtest/shots.mjs#L10-L20) | UI/Node module for shots. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Screenshots of the served web page (serve/web) in its new states, against the mock server (no model):. Key declarations: turn, fence, on. Additional declarations: [`fence`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/shots.mjs#L11-L14); [`on`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/shots.mjs#L12-L15); [`seedChats`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/shots.mjs#L21-L24). | [`L10–L20`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/webtest/shots.mjs#L10-L20) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
