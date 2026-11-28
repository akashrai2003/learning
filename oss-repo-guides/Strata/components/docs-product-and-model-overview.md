# Docs product and model overview

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 21 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **docs product and model overview**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .md: 21. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`docs/DETAILS.md`](../../../../OSS/Strata/docs/DETAILS.md#L1-L11) | Documentation for DETAILS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md#L1-L11) |
| [`docs/HOW_IT_WORKS.md`](../../../../OSS/Strata/docs/HOW_IT_WORKS.md#L1-L11) | Documentation for HOW IT WORKS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md#L1-L11) |
| [`docs/LLAMA_SWAP.md`](../../../../OSS/Strata/docs/LLAMA_SWAP.md#L1-L11) | Documentation for LLAMA SWAP. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/LLAMA_SWAP.md#L1-L11) |
| [`docs/RADEON_780M.md`](../../../../OSS/Strata/docs/RADEON_780M.md#L1-L11) | Documentation for RADEON 780M. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/RADEON_780M.md#L1-L11) |
| [`docs/README.md`](../../../../OSS/Strata/docs/README.md#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/README.md#L1-L11) |
| [`docs/RELEASE_GRID.md`](../../../../OSS/Strata/docs/RELEASE_GRID.md#L1-L11) | Documentation for RELEASE GRID. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/RELEASE_GRID.md#L1-L11) |
| [`docs/SETTINGS.md`](../../../../OSS/Strata/docs/SETTINGS.md#L1-L11) | Documentation for SETTINGS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/SETTINGS.md#L1-L11) |
| [`docs/SPLIT_ENGINE.md`](../../../../OSS/Strata/docs/SPLIT_ENGINE.md#L1-L11) | Documentation for SPLIT ENGINE. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/SPLIT_ENGINE.md#L1-L11) |
| [`docs/SPLIT_SERVE.md`](../../../../OSS/Strata/docs/SPLIT_SERVE.md#L1-L11) | Documentation for SPLIT SERVE. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/SPLIT_SERVE.md#L1-L11) |
| [`docs/TROUBLESHOOTING.md`](../../../../OSS/Strata/docs/TROUBLESHOOTING.md#L1-L11) | Documentation for TROUBLESHOOTING. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/TROUBLESHOOTING.md#L1-L11) |
| [`docs/VRAM_ELASTIC.md`](../../../../OSS/Strata/docs/VRAM_ELASTIC.md#L1-L11) | Documentation for VRAM ELASTIC. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/VRAM_ELASTIC.md#L1-L11) |
| [`docs/release-notes-0.2.0.md`](../../../../OSS/Strata/docs/release-notes-0.2.0.md#L3-L13) | Documentation for release notes 0 2 0. Its headings organize the contract or experiment; compare claims to code and revision context. Opening note: 0.2.0: Strata is now an app, a Terminal and an engine; installers that carry the engine; pictures on by default on NVIDIA and AMD cards; faster defaults for NVIDIA 12-16 GB cards,. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.0.md#L3-L13) |
| [`docs/release-notes-0.2.1.md`](../../../../OSS/Strata/docs/release-notes-0.2.1.md#L3-L13) | Documentation for release notes 0 2 1. Its headings organize the contract or experiment; compare claims to code and revision context. Opening note: 0.2.1: a task board in the app, pictures on the Mac and on Intel Arc cards, strata bench run with a fixed standard benchmark, faster downloads, Docker images, and your own engine s. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.1.md#L3-L13) |
| [`docs/release-notes-0.2.2.md`](../../../../OSS/Strata/docs/release-notes-0.2.2.md#L3-L13) | Documentation for release notes 0 2 2. Its headings organize the contract or experiment; compare claims to code and revision context. Opening note: 0.2.2: Gyro on Intel Arc cards and on Macs, faster Gyro on NVIDIA cards, a Main / Helper / Off choice for each graphics card, one models folder for the app and the Terminal, an eng. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.2.md#L3-L13) |
| [`docs/release-notes-0.2.3.1.md`](../../../../OSS/Strata/docs/release-notes-0.2.3.1.md#L3-L13) | Documentation for release notes 0 2 3 1. Its headings organize the contract or experiment; compare claims to code and revision context. Opening note: 0.2.3.1: a small fix for setup stopping on the Windows NVIDIA package. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.3.1.md#L3-L13) |
| [`docs/release-notes-0.2.3.md`](../../../../OSS/Strata/docs/release-notes-0.2.3.md#L3-L13) | Documentation for release notes 0 2 3. Its headings organize the contract or experiment; compare claims to code and revision context. Opening note: 0.2.3: faster Strix Halo, Intel Arc as a released engine package, the DFlash2 drafter (opt-in, Terminal only), a calmer agent chat when the context fills up, and a steadier Termina. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.3.md#L3-L13) |
| [`docs/release-notes-0.2.4.1.md`](../../../../OSS/Strata/docs/release-notes-0.2.4.1.md#L1-L11) | Documentation for release notes 0 2 4 1. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.4.1.md#L1-L11) |
| [`docs/release-notes-0.2.4.2.md`](../../../../OSS/Strata/docs/release-notes-0.2.4.2.md#L1-L11) | Documentation for release notes 0 2 4 2. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.4.2.md#L1-L11) |
| [`docs/release-notes-0.2.4.md`](../../../../OSS/Strata/docs/release-notes-0.2.4.md#L1-L11) | Documentation for release notes 0 2 4. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.4.md#L1-L11) |
| [`docs/release-notes-0.2.7.md`](../../../../OSS/Strata/docs/release-notes-0.2.7.md#L1-L11) | Documentation for release notes 0 2 7. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/release-notes-0.2.7.md#L1-L11) |
| [`docs/work/README.md`](../../../../OSS/Strata/docs/work/README.md#L1-L5) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/work/README.md#L1-L5) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
