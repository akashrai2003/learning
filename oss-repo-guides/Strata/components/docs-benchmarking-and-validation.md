# Benchmark evidence and validation protocol

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

Benchmark evidence and validation protocol

These documents define how to read or produce benchmark results and capability statements. Every measured claim depends on exact build, machine, workload, settings, and whether the protocol is activated. Use them as evidence rules; do not treat an older result folder as a current universal guarantee.

**File mix:** .md: 5. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`docs/A770_SPEED_SPEC.md`](../../../../OSS/Strata/docs/A770_SPEED_SPEC.md#L394-L404) | Documentation for A770 SPEED SPEC. Its headings organize the contract or experiment; compare claims to code and revision context. Key declarations: is. | [`L394–L404`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/A770_SPEED_SPEC.md#L394-L404) |
| [`docs/BENCHMARK_PROTOCOL.md`](../../../../OSS/Strata/docs/BENCHMARK_PROTOCOL.md#L1-L11) | Documentation for BENCHMARK PROTOCOL. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/BENCHMARK_PROTOCOL.md#L1-L11) |
| [`docs/CAPABILITIES.md`](../../../../OSS/Strata/docs/CAPABILITIES.md#L1-L11) | Documentation for CAPABILITIES. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/CAPABILITIES.md#L1-L11) |
| [`docs/COMMUNITY_BENCHMARKS.md`](../../../../OSS/Strata/docs/COMMUNITY_BENCHMARKS.md#L157-L167) | Documentation for COMMUNITY BENCHMARKS. Its headings organize the contract or experiment; compare claims to code and revision context. Key declarations: and. | [`L157–L167`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/COMMUNITY_BENCHMARKS.md#L157-L167) |
| [`docs/TEST_REQUESTS.md`](../../../../OSS/Strata/docs/TEST_REQUESTS.md#L1-L11) | Documentation for TEST REQUESTS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/TEST_REQUESTS.md#L1-L11) |

## Study exercise

Select one report and write its hardware, version, model, quant, workload, and unmeasured limits before interpreting the number.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
