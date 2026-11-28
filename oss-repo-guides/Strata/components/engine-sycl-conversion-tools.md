# Engine sycl conversion tools

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 12 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine sycl conversion tools**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .sh: 5, .py: 3, [no extension]: 1, .unitrace: 1, .tok: 1, .service: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/sycl/tools/Dockerfile`](../../../../OSS/Strata/engine/sycl/tools/Dockerfile#L1-L9) | Supporting file for Dockerfile. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L9`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/Dockerfile#L1-L9) |
| [`engine/sycl/tools/Dockerfile.unitrace`](../../../../OSS/Strata/engine/sycl/tools/Dockerfile.unitrace#L1-L8) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L8`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/Dockerfile.unitrace#L1-L8) |
| [`engine/sycl/tools/build.sh`](../../../../OSS/Strata/engine/sycl/tools/build.sh#L2-L12) | Supporting file for build. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/build.sh#L2-L12) |
| [`engine/sycl/tools/data/prompt_deadlock_2744.tok`](../../../../OSS/Strata/engine/sycl/tools/data/prompt_deadlock_2744.tok#L1) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/data/prompt_deadlock_2744.tok#L1) |
| [`engine/sycl/tools/fixups.py`](../../../../OSS/Strata/engine/sycl/tools/fixups.py#L10-L20) | Python module/tool for fixups. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Hand fixes on top of the SYCLomatic output (sycl/tools/migrate.sh). Key declarations: edit, sub, all_sources. Additional declarations: [`sub`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/fixups.py#L19-L22); [`all_sources`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/fixups.py#L22-L25); [`integrated`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/fixups.py#L31-L34). | [`L10–L20`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/fixups.py#L10-L20) |
| [`engine/sycl/tools/get-cuda-headers.sh`](../../../../OSS/Strata/engine/sycl/tools/get-cuda-headers.sh#L2-L12) | Supporting file for get cuda headers. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/get-cuda-headers.sh#L2-L12) |
| [`engine/sycl/tools/gpustat.py`](../../../../OSS/Strata/engine/sycl/tools/gpustat.py#L26-L36) | Python module/tool for gpustat. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: GPU telemetry sampler for an Intel Arc on the xe driver (runs as root: sycl/tools/gpustat.service). Key declarations: find_card, vram_total_mb, card_name. Additional declarations: [`vram_total_mb`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/gpustat.py#L40-L43); [`card_name`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/gpustat.py#L51-L54); [`pcie_link`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/gpustat.py#L68-L71). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/gpustat.py#L26-L36) |
| [`engine/sycl/tools/gpustat.service`](../../../../OSS/Strata/engine/sycl/tools/gpustat.service#L1-L10) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L10`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/gpustat.service#L1-L10) |
| [`engine/sycl/tools/merge_upstream.py`](../../../../OSS/Strata/engine/sycl/tools/merge_upstream.py#L6-L16) | Python module/tool for merge upstream. Follow the module entry or named function at the linked line, then its caller and tests. Key declarations: hashes. | [`L6–L16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/merge_upstream.py#L6-L16) |
| [`engine/sycl/tools/migrate.sh`](../../../../OSS/Strata/engine/sycl/tools/migrate.sh#L2-L12) | Supporting file for migrate. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/migrate.sh#L2-L12) |
| [`engine/sycl/tools/normalize.sh`](../../../../OSS/Strata/engine/sycl/tools/normalize.sh#L2-L12) | Supporting file for normalize. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/normalize.sh#L2-L12) |
| [`engine/sycl/tools/test_prompt_deadlock.sh`](../../../../OSS/Strata/engine/sycl/tools/test_prompt_deadlock.sh#L2-L12) | Test/probe/fixture for prompt deadlock. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/tools/test_prompt_deadlock.sh#L2-L12) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
