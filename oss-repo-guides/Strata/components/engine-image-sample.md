# Engine image sample

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine image sample**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 2. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine image interfaces](./engine-image-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/image/sample/qi21_sampler.cpp`](../../../../OSS/Strata/engine/src/image/sample/qi21_sampler.cpp#L23-L33) | Native implementation for qi21 sampler. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/sample/qi21_sampler.cpp - see include/strata/image/qi21_sampler.hpp. Key declarations: qi21_parse_sigmas, qi21_timestep, qi21_euler_step. Additional declarations: [`qi21_timestep`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler.cpp#L45-L48); [`qi21_euler_step`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler.cpp#L47-L50). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler.cpp#L23-L33) |
| [`engine/src/image/sample/qi21_sampler_check_main.cpp`](../../../../OSS/Strata/engine/src/image/sample/qi21_sampler_check_main.cpp#L31-L41) | Native implementation for qi21 sampler check main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/sample/qi21_sampler_check_main.cpp - test program strata-sampler-check (not shipped): Strata's Turbo. Key declarations: read_f32, bits, ulps. Additional declarations: [`bits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler_check_main.cpp#L40-L43); [`ulps`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler_check_main.cpp#L47-L50); [`Cmp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler_check_main.cpp#L56-L59). | [`L31–L41`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/sample/qi21_sampler_check_main.cpp#L31-L41) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
