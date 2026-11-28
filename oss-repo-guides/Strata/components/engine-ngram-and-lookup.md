# Engine ngram and lookup

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine ngram and lookup**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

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

- [Engine ngram interfaces](./engine-ngram-interfaces.md)
- [Engine platform interfaces](./engine-platform-interfaces.md)
- [Engine artifact interfaces](./engine-artifact-interfaces.md)
- [Engine runtime core](./engine-runtime-core.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/ngram/hy4_engram_reader.cpp`](../../../../OSS/Strata/engine/src/ngram/hy4_engram_reader.cpp#L12-L22) | Native implementation for hy4 engram reader. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/ngram/hy4_engram_reader.cpp - 4-Module Native 8-Bit Engram (PLE) Reader for Hy4-Flash. Key declarations: seek_abs, Fp8E4M3Lut, Hy4EngramReader::fp8_e4m3_to_f32. Additional declarations: [`Fp8E4M3Lut`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/hy4_engram_reader.cpp#L20-L23); [`Hy4EngramReader::fp8_e4m3_to_f32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/hy4_engram_reader.cpp#L43-L46); [`Hy4EngramReader::close`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/hy4_engram_reader.cpp#L47-L50). | [`L12–L22`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/hy4_engram_reader.cpp#L12-L22) |
| [`engine/src/ngram/ple_reader.cpp`](../../../../OSS/Strata/engine/src/ngram/ple_reader.cpp#L22-L32) | Native implementation for ple reader. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/ngram/ple_reader.cpp - see include/strata/ngram/ple_reader.hpp. Key declarations: ReaderStats::percentile, RowCache, init. Additional declarations: [`RowCache`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader.cpp#L37-L40); [`init`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader.cpp#L45-L48); [`mix`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader.cpp#L53-L56). | [`L22–L32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader.cpp#L22-L32) |
| [`engine/src/ngram/ple_reader_stress_test.cpp`](../../../../OSS/Strata/engine/src/ngram/ple_reader_stress_test.cpp#L69-L79) | Test/probe/fixture for ple reader stress. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/ngram/ple_reader_stress_test.cpp - #3602: the direct table reader under load, every delivered row compared byte. Key declarations: fill_row, Spec, make_table. Additional declarations: [`Spec`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_stress_test.cpp#L79-L82); [`make_table`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_stress_test.cpp#L87-L90); [`Ref`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_stress_test.cpp#L103-L106). | [`L69–L79`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_stress_test.cpp#L69-L79) |
| [`engine/src/ngram/ple_reader_test.cpp`](../../../../OSS/Strata/engine/src/ngram/ple_reader_test.cpp#L48-L58) | Test/probe/fixture for ple reader. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/ngram/ple_reader_test.cpp - plan v0.3 P2: the direct SSD row reader against ground truth. Key declarations: expected_row, make_table, check_rows. Additional declarations: [`make_table`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_test.cpp#L53-L56); [`check_rows`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_test.cpp#L65-L68); [`check_coalescing`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_test.cpp#L86-L89). | [`L48–L58`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/ngram/ple_reader_test.cpp#L48-L58) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
