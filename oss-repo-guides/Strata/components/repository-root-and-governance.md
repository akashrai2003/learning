# Repository root and governance

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 9 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **repository root and governance**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** [no extension]: 3, .md: 3, .bat: 2, .sh: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`.gitattributes`](../../../../OSS/Strata/.gitattributes#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.gitattributes#L1-L11) |
| [`.gitignore`](../../../../OSS/Strata/.gitignore#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.gitignore#L1-L11) |
| [`AGENTS.md`](../../../../OSS/Strata/AGENTS.md#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md#L1-L11) |
| [`LICENSE`](../../../../OSS/Strata/LICENSE#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/LICENSE#L1-L11) |
| [`README.md`](../../../../OSS/Strata/README.md#L28-L38) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L28–L38`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md#L28-L38) |
| [`START-HERE.bat`](../../../../OSS/Strata/START-HERE.bat#L1-L11) | Supporting file for START HERE. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/START-HERE.bat#L1-L11) |
| [`SUPPORTERS.md`](../../../../OSS/Strata/SUPPORTERS.md#L1-L11) | Documentation for SUPPORTERS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/SUPPORTERS.md#L1-L11) |
| [`UPDATE.bat`](../../../../OSS/Strata/UPDATE.bat#L1-L7) | Supporting file for UPDATE. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L7`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/UPDATE.bat#L1-L7) |
| [`setup.sh`](../../../../OSS/Strata/setup.sh#L2-L12) | Supporting file for setup. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/setup.sh#L2-L12) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
