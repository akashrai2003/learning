# Engine tensor parallel

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine tensor parallel**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 2, .txt: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine tp interfaces](./engine-tp-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/tp/CMakeLists.txt`](../../../../OSS/Strata/engine/src/tp/CMakeLists.txt#L1-L11) | Supporting file for CMake Lists. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/CMakeLists.txt#L1-L11) |
| [`engine/src/tp/mpi_runtime.cpp`](../../../../OSS/Strata/engine/src/tp/mpi_runtime.cpp#L38-L48) | Native implementation for mpi runtime. The linked type or function is the nearest map into the file; follow its callers and paired tests. Key declarations: MpiRuntime::check, MpiRuntime::wait, MpiRuntime::broadcast. Additional declarations: [`MpiRuntime::wait`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/mpi_runtime.cpp#L45-L48); [`MpiRuntime::broadcast`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/mpi_runtime.cpp#L59-L62); [`MpiRuntime::broadcast_control`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/mpi_runtime.cpp#L66-L69). | [`L38–L48`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/mpi_runtime.cpp#L38-L48) |
| [`engine/src/tp/nccl_session.cpp`](../../../../OSS/Strata/engine/src/tp/nccl_session.cpp#L7-L17) | Native implementation for nccl session. The linked type or function is the nearest map into the file; follow its callers and paired tests. Key declarations: cuda_check, rank_, NcclSession::abort. Additional declarations: [`rank_`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/nccl_session.cpp#L13-L16); [`NcclSession::abort`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/nccl_session.cpp#L34-L37); [`NcclSession::ready`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/nccl_session.cpp#L42-L45). | [`L7–L17`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/tp/nccl_session.cpp#L7-L17) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 45 — Distributed Inference Parallelism](../../../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md)

### Combined weekly plans
- [Week 26: Distributed fundamentals on available hardware](../../../weeks/week-26.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
