# Engine sycl program

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 1 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine sycl program**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine sycl interfaces](./engine-sycl-interfaces.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)
- [Device discovery and runtime policy](./engine-runtime-device-execution-policy.md)
- [Engine program interfaces](./engine-program-interfaces.md)
- [Conversation and session state](./engine-runtime-conversation-state.md)
- [Engine kernels cpu contracts](./engine-kernels-cpu-contracts.md)
- [Engine spec interfaces](./engine-spec-interfaces.md)
- [Expert placement, pinning, and transfers](./engine-runtime-expert-residency-io.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/sycl/src/program/generate.cpp`](../../../../OSS/Strata/engine/sycl/src/program/generate.cpp#L152-L162) | Native implementation for generate. The linked type or function is the nearest map into the file; follow its callers and paired tests. Key declarations: sycl_mirror_adapt, under_wddm, pin_blobs_on. Additional declarations: [`under_wddm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/src/program/generate.cpp#L163-L166); [`pin_blobs_on`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/src/program/generate.cpp#L217-L220); [`pin_blobs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/src/program/generate.cpp#L261-L264). | [`L152–L162`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/src/program/generate.cpp#L152-L162) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
