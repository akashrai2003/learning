# Terminal data quantization quality

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal data quantization quality**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .txt: 5, .json: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/data/quant_quality/v1/agent.txt`](../../../../OSS/Strata/terminal/data/quant_quality/v1/agent.txt#L19-L29) | Supporting file for agent. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. Key declarations: test_parse_duration, parse_duration. Additional declarations: [`parse_duration`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/agent.txt#L44-L47). | [`L19–L29`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/agent.txt#L19-L29) |
| [`terminal/data/quant_quality/v1/code.txt`](../../../../OSS/Strata/terminal/data/quant_quality/v1/code.txt#L4-L14) | Supporting file for code. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. Opening note: Minimal GGUF v3 header reader - no ggml, no gguf-py. Key declarations: has, TensorInfo, elements. Additional declarations: [`TensorInfo`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/code.txt#L52-L55); [`elements`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/code.txt#L60-L63); [`expected_bytes`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/code.txt#L66-L69). | [`L4–L14`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/code.txt#L4-L14) |
| [`terminal/data/quant_quality/v1/docs.txt`](../../../../OSS/Strata/terminal/data/quant_quality/v1/docs.txt#L37-L47) | Supporting file for docs. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L37–L47`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/docs.txt#L37-L47) |
| [`terminal/data/quant_quality/v1/english.txt`](../../../../OSS/Strata/terminal/data/quant_quality/v1/english.txt#L1-L11) | Supporting file for english. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/english.txt#L1-L11) |
| [`terminal/data/quant_quality/v1/multilingual.txt`](../../../../OSS/Strata/terminal/data/quant_quality/v1/multilingual.txt#L5-L15) | Supporting file for multilingual. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L5–L15`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/multilingual.txt#L5-L15) |
| [`terminal/data/quant_quality/v1/set.ids.json`](../../../../OSS/Strata/terminal/data/quant_quality/v1/set.ids.json#L1) | Configuration/build metadata for set ids. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/quant_quality/v1/set.ids.json#L1) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
