# Github release and ci workflows

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 13 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **github release and ci workflows**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .yml: 13. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`.github/workflows/backends.yml`](../../../../OSS/Strata/.github/workflows/backends.yml#L3-L13) | Configuration/build metadata for backends. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/backends.yml#L3-L13) |
| [`.github/workflows/check.yml`](../../../../OSS/Strata/.github/workflows/check.yml#L3-L13) | Configuration/build metadata for check. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/check.yml#L3-L13) |
| [`.github/workflows/docker-images.yml`](../../../../OSS/Strata/.github/workflows/docker-images.yml#L3-L13) | Configuration/build metadata for docker images. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/docker-images.yml#L3-L13) |
| [`.github/workflows/docs.yml`](../../../../OSS/Strata/.github/workflows/docs.yml#L3-L13) | Configuration/build metadata for docs. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/docs.yml#L3-L13) |
| [`.github/workflows/intake.yml`](../../../../OSS/Strata/.github/workflows/intake.yml#L3-L13) | Configuration/build metadata for intake. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/intake.yml#L3-L13) |
| [`.github/workflows/intel-runner.yml`](../../../../OSS/Strata/.github/workflows/intel-runner.yml#L163-L173) | Configuration/build metadata for intel runner. The key/value structure controls selection or packaging; trace each important key to its reader. Key declarations: bytes_to_unicode, decode_ids, find_tok. Additional declarations: [`decode_ids`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/intel-runner.yml#L175-L178); [`find_tok`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/intel-runner.yml#L191-L194); [`run_serve_check`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/intel-runner.yml#L208-L211). | [`L163–L173`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/intel-runner.yml#L163-L173) |
| [`.github/workflows/metal-build.yml`](../../../../OSS/Strata/.github/workflows/metal-build.yml#L3-L13) | Configuration/build metadata for build. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/metal-build.yml#L3-L13) |
| [`.github/workflows/reopen.yml`](../../../../OSS/Strata/.github/workflows/reopen.yml#L3-L13) | Configuration/build metadata for reopen. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/reopen.yml#L3-L13) |
| [`.github/workflows/scripts-test.yml`](../../../../OSS/Strata/.github/workflows/scripts-test.yml#L1-L11) | Configuration/build metadata for scripts test. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/scripts-test.yml#L1-L11) |
| [`.github/workflows/snapshot.yml`](../../../../OSS/Strata/.github/workflows/snapshot.yml#L3-L13) | Configuration/build metadata for snapshot. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/snapshot.yml#L3-L13) |
| [`.github/workflows/terminal-minimal-server.yml`](../../../../OSS/Strata/.github/workflows/terminal-minimal-server.yml#L1-L11) | Configuration/build metadata for terminal minimal server. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/terminal-minimal-server.yml#L1-L11) |
| [`.github/workflows/terminal-portable-monitor.yml`](../../../../OSS/Strata/.github/workflows/terminal-portable-monitor.yml#L1-L11) | Configuration/build metadata for terminal portable monitor. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/terminal-portable-monitor.yml#L1-L11) |
| [`.github/workflows/title-area.yml`](../../../../OSS/Strata/.github/workflows/title-area.yml#L3-L13) | Configuration/build metadata for title area. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/workflows/title-area.yml#L3-L13) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
