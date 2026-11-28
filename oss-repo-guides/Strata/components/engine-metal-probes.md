# Engine probes

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine probes**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 3, .c: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Device discovery and runtime policy](./engine-runtime-device-execution-policy.md)
- [Conversation and session state](./engine-runtime-conversation-state.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/metal/probe/mkfile.c`](../../../../OSS/Strata/engine/metal/probe/mkfile.c#L8-L18) | Native implementation for mkfile. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: mkfile.c - write a dense test file of N GiB with F_NOCACHE (so it is not left in the page cache):. Key declarations: main. | [`L8–L18`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mkfile.c#L8-L18) |
| [`engine/metal/probe/mtl_doorbell.cpp`](../../../../OSS/Strata/engine/metal/probe/mtl_doorbell.cpp#L18-L28) | Native implementation for mtl doorbell. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: mtl_doorbell.cpp - can Strata's doorbell protocol run on Metal?. Key declarations: now_us, SpinArgs, spin. Additional declarations: [`SpinArgs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_doorbell.cpp#L24-L27); [`spin`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_doorbell.cpp#L25-L28); [`TickArgs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_doorbell.cpp#L32-L35). | [`L18–L28`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_doorbell.cpp#L18-L28) |
| [`engine/metal/probe/mtl_probe.cpp`](../../../../OSS/Strata/engine/metal/probe/mtl_probe.cpp#L26-L36) | Native implementation for mtl probe. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: mtl_probe.cpp - M5 Max checks for the Metal device-interface design (mac-design stream). Key declarations: now_ms, AxpyArgs, axpy. Additional declarations: [`AxpyArgs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_probe.cpp#L33-L36); [`axpy`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_probe.cpp#L34-L37); [`ProbeArgs`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_probe.cpp#L38-L41). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/mtl_probe.cpp#L26-L36) |
| [`engine/metal/probe/window_probe.cpp`](../../../../OSS/Strata/engine/metal/probe/window_probe.cpp#L40-L50) | Native implementation for window probe. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: metal/probe/window_probe.cpp - the Metal decode window on its own: Window::init and a few windows of one token, without the engine around it. Key declarations: main. | [`L40–L50`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/probe/window_probe.cpp#L40-L50) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
