# Cross-platform memory and file I/O

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

Cross-platform memory and file I/O

This source group provides the OS-facing memory, direct-file, I/O-priority, and allocation helpers used by engine buffers and loaders. The public platform interfaces let the core avoid duplicating platform calls; behavior still differs by OS and driver. Read the interface, platform implementation and one call site together.

**File mix:** .cpp: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine platform interfaces](./engine-platform-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/platform/direct_file.cpp`](../../../../OSS/Strata/engine/src/platform/direct_file.cpp#L27-L37) | Native implementation for direct file. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/platform/direct_file.cpp - see include/strata/platform/direct_file.hpp. Key declarations: now_us, DirectFile::alloc_aligned, DirectFile::free_aligned. Additional declarations: [`DirectFile::alloc_aligned`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/direct_file.cpp#L32-L35); [`DirectFile::free_aligned`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/direct_file.cpp#L41-L44); [`Pending`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/direct_file.cpp#L54-L57). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/direct_file.cpp#L27-L37) |
| [`engine/src/platform/io_priority.cpp`](../../../../OSS/Strata/engine/src/platform/io_priority.cpp#L18-L28) | Native implementation for io priority. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: #4733: see include/strata/platform/io_priority.hpp. Key declarations: restore_normal_io_priority. | [`L18–L28`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/io_priority.cpp#L18-L28) |
| [`engine/src/platform/memory.cpp`](../../../../OSS/Strata/engine/src/platform/memory.cpp#L23-L33) | Native implementation for memory. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/platform/memory.cpp - see include/strata/platform/memory.hpp. Key declarations: lock_resident, lock_resident_ranges, unlock_resident. Additional declarations: [`lock_resident_ranges`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory.cpp#L62-L65); [`unlock_resident`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory.cpp#L105-L108); [`gpu_shared_memory_budget`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory.cpp#L112-L115). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory.cpp#L23-L33) |
| [`engine/src/platform/memory_test.cpp`](../../../../OSS/Strata/engine/src/platform/memory_test.cpp#L17-L27) | Test/probe/fixture for memory. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/platform/memory_test.cpp - plan v0.3 P0.1: lock_resident on a 256 MiB region (CPU only, no GPU, no model). Key declarations: gib, file_cache_keeps_cases, Case. Additional declarations: [`file_cache_keeps_cases`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory_test.cpp#L20-L23); [`Case`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory_test.cpp#L22-L25); [`file_tier_prefers_direct_cases`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory_test.cpp#L77-L80). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/platform/memory_test.cpp#L17-L27) |

## Study exercise

Trace an allocation or read from interface to OS-specific mechanism. Record fallback behavior when pinning or direct I/O is unavailable.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
