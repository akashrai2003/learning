# Github issue forms

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **github issue forms**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .yml: 6. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`.github/ISSUE_TEMPLATE/amd_split_report.yml`](../../../../OSS/Strata/.github/ISSUE_TEMPLATE/amd_split_report.yml#L1-L11) | Configuration/build metadata for amd split report. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ISSUE_TEMPLATE/amd_split_report.yml#L1-L11) |
| [`.github/ISSUE_TEMPLATE/benchmark.yml`](../../../../OSS/Strata/.github/ISSUE_TEMPLATE/benchmark.yml#L1-L11) | Configuration/build metadata for benchmark. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ISSUE_TEMPLATE/benchmark.yml#L1-L11) |
| [`.github/ISSUE_TEMPLATE/bug_report.yml`](../../../../OSS/Strata/.github/ISSUE_TEMPLATE/bug_report.yml#L1-L11) | Configuration/build metadata for bug report. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ISSUE_TEMPLATE/bug_report.yml#L1-L11) |
| [`.github/ISSUE_TEMPLATE/config.yml`](../../../../OSS/Strata/.github/ISSUE_TEMPLATE/config.yml#L1-L5) | Configuration/build metadata for config. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ISSUE_TEMPLATE/config.yml#L1-L5) |
| [`.github/ISSUE_TEMPLATE/feature_request.yml`](../../../../OSS/Strata/.github/ISSUE_TEMPLATE/feature_request.yml#L1-L11) | Configuration/build metadata for feature request. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ISSUE_TEMPLATE/feature_request.yml#L1-L11) |
| [`.github/ISSUE_TEMPLATE/question.yml`](../../../../OSS/Strata/.github/ISSUE_TEMPLATE/question.yml#L1-L11) | Configuration/build metadata for question. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ISSUE_TEMPLATE/question.yml#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
