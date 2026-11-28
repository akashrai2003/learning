# Engine tp interfaces

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine tp interfaces**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .hpp: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/include/strata/tp/limits.hpp`](../../../../OSS/Strata/engine/include/strata/tp/limits.hpp#L1-L7) | Native interface and contract for limits. Start at the linked type or function and follow its implementations and callers. | [`L1–L7`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/limits.hpp#L1-L7) |
| [`engine/include/strata/tp/mpi_runtime.hpp`](../../../../OSS/Strata/engine/include/strata/tp/mpi_runtime.hpp#L12-L22) | Native interface and contract for mpi runtime. Start at the linked type or function and follow its implementations and callers. Key declarations: MpiRuntime, rank, size. Additional declarations: [`rank`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/mpi_runtime.hpp#L18-L21); [`size`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/mpi_runtime.hpp#L19-L22); [`local_rank`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/mpi_runtime.hpp#L20-L23). | [`L12–L22`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/mpi_runtime.hpp#L12-L22) |
| [`engine/include/strata/tp/nccl_session.hpp`](../../../../OSS/Strata/engine/include/strata/tp/nccl_session.hpp#L8-L18) | Native interface and contract for nccl session. Start at the linked type or function and follow its implementations and callers. Key declarations: NcclSession, rank, size. Additional declarations: [`rank`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/nccl_session.hpp#L23-L26); [`size`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/nccl_session.hpp#L24-L27). | [`L8–L18`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/nccl_session.hpp#L8-L18) |
| [`engine/include/strata/tp/packet.hpp`](../../../../OSS/Strata/engine/include/strata/tp/packet.hpp#L14-L24) | Native interface and contract for packet. Start at the linked type or function and follow its implementations and callers. Key declarations: Packet, append, bytes. Additional declarations: [`append`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/packet.hpp#L17-L20); [`bytes`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/packet.hpp#L21-L24); [`write`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/packet.hpp#L25-L28). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/tp/packet.hpp#L14-L24) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
