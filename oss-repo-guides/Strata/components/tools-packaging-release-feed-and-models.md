# Tools packaging release feed and models

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **tools packaging release feed and models**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 3, .md: 2. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Source installer, model catalog, and orchestration](./terminal-source-setup-and-model-catalog.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`tools/packaging/UPDATES.md`](../../../../OSS/Strata/tools/packaging/UPDATES.md#L1-L11) | Documentation for UPDATES. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/UPDATES.md#L1-L11) |
| [`tools/packaging/feed_tool.py`](../../../../OSS/Strata/tools/packaging/feed_tool.py#L51-L61) | Python module/tool for feed tool. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The release-side tool for the update feed: keys, signed packages, archives, the signed feed. Key declarations: _inside_git, _sha256, _load_key. Additional declarations: [`_sha256`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/feed_tool.py#L58-L61); [`_load_key`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/feed_tool.py#L66-L69); [`keygen`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/feed_tool.py#L73-L76). | [`L51–L61`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/feed_tool.py#L51-L61) |
| [`tools/packaging/make_local_feed.py`](../../../../OSS/Strata/tools/packaging/make_local_feed.py#L40-L50) | Python module/tool for make local feed. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Build a LOCAL, TEST-SIGNED release folder (a feed) from a Terminal archive and engine packages, to try install.sh, install.ps1, strata update and strata launch end to end without a. Key declarations: extract_terminal, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/make_local_feed.py#L55-L58). | [`L40–L50`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/make_local_feed.py#L40-L50) |
| [`tools/packaging/make_model_release.py`](../../../../OSS/Strata/tools/packaging/make_model_release.py#L61-L71) | Python module/tool for make model release. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: A model release, planned: what would be built, signed and uploaded for a new model, from the intake report. Key declarations: gib, box_for, scan_upload. Additional declarations: [`box_for`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/make_model_release.py#L65-L68); [`scan_upload`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/make_model_release.py#L72-L75); [`renamed`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/make_model_release.py#L90-L93). | [`L61–L71`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/make_model_release.py#L61-L71) |
| [`tools/packaging/templates/model-release/RELEASE-NOTES.md`](../../../../OSS/Strata/tools/packaging/templates/model-release/RELEASE-NOTES.md#L2-L12) | Documentation for RELEASE NOTES. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/packaging/templates/model-release/RELEASE-NOTES.md#L2-L12) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
