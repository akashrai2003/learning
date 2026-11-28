# App host entry and project config

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 8 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **app host entry and project config**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .json: 3, .md: 2, [no extension]: 1, .html: 1, .ts: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/host/.gitignore`](../../../../OSS/Strata/app/host/.gitignore#L1-L8) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L8`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/.gitignore#L1-L8) |
| [`app/host/README.md`](../../../../OSS/Strata/app/host/README.md#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/README.md#L1-L11) |
| [`app/host/audit-fixes/README.md`](../../../../OSS/Strata/app/host/audit-fixes/README.md#L1-L5) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/audit-fixes/README.md#L1-L5) |
| [`app/host/index.html`](../../../../OSS/Strata/app/host/index.html#L1-L11) | UI/Node module for index. The exported component/handler is the entry; follow its call sites to learn the state and API contract. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/index.html#L1-L11) |
| [`app/host/package-lock.json`](../../../../OSS/Strata/app/host/package-lock.json#L1-L11) | Configuration/build metadata for package. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/package-lock.json#L1-L11) |
| [`app/host/package.json`](../../../../OSS/Strata/app/host/package.json#L1-L11) | Configuration/build metadata for package. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/package.json#L1-L11) |
| [`app/host/tsconfig.json`](../../../../OSS/Strata/app/host/tsconfig.json#L1-L11) | Configuration/build metadata for tsconfig. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/tsconfig.json#L1-L11) |
| [`app/host/vite.config.ts`](../../../../OSS/Strata/app/host/vite.config.ts#L1-L11) | UI/Node module for vite config. The exported component/handler is the entry; follow its call sites to learn the state and API contract. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/vite.config.ts#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
