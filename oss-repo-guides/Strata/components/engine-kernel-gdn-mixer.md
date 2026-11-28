# Gated DeltaNet (GDN) kernels

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

Gated DeltaNet (GDN) kernels

GDN kernels implement recurrent state/mixer work that accompanies attention. Chunking and recurrence alter the prompt-vs-decode work shape; parity and harness sources are there to compare numerical results and selected execution paths. Match each implementation to its mathematical reference and state layout.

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

- [Engine kernel api contracts](./engine-kernel-api-contracts.md)
- [Engine prefill interfaces](./engine-prefill-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/kernels/gdn_chunk_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/gdn_chunk_parity.cpp#L41-L51) | Test/probe/fixture for gdn chunk. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/gdn_chunk_parity.cpp - v100/gdn-chunk: the chunked GDN prompt recurrence vs the token recurrence. Key declarations: check, half_to_float, Rng. Additional declarations: [`half_to_float`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_chunk_parity.cpp#L49-L52); [`Rng`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_chunk_parity.cpp#L56-L59); [`uni`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_chunk_parity.cpp#L59-L62). | [`L41–L51`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_chunk_parity.cpp#L41-L51) |
| [`engine/src/kernels/gdn_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/gdn_parity.cpp#L38-L48) | Test/probe/fixture for gdn. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/gdn_parity.cpp - P2.S2's test for the GDN recurrence, the conv and the two norms. Key declarations: check, sigmoid_f, rel_l1. Additional declarations: [`sigmoid_f`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_parity.cpp#L45-L48); [`rel_l1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_parity.cpp#L89-L92); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_parity.cpp#L100-L103). | [`L38–L48`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/gdn_parity.cpp#L38-L48) |

## Study exercise

Explain the equivalence checked by one GDN parity case and why chunk size can change performance without changing the recurrence result.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
