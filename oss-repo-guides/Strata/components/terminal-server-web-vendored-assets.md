# Terminal server web vendored assets

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 24 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal server web vendored assets**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .woff2: 20, [no extension]: 1, .json: 1, .css: 1, .js: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/web/vendor/katex/LICENSE`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/LICENSE#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/web/vendor/katex/LICENSE#L1-L11) |
| [`terminal/serve/web/vendor/katex/PROVENANCE.json`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/PROVENANCE.json#L1-L11) | Configuration/build metadata for PROVENANCE. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/web/vendor/katex/PROVENANCE.json#L1-L11) |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_AMS-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_AMS-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Caligraphic-Bold.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Caligraphic-Bold.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Caligraphic-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Caligraphic-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Fraktur-Bold.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Fraktur-Bold.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Fraktur-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Fraktur-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-Bold.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-Bold.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-BoldItalic.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-BoldItalic.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-Italic.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-Italic.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Main-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Math-BoldItalic.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Math-BoldItalic.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Math-Italic.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Math-Italic.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_SansSerif-Bold.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_SansSerif-Bold.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_SansSerif-Italic.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_SansSerif-Italic.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_SansSerif-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_SansSerif-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Script-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Script-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size1-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size1-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size2-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size2-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size3-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size3-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size4-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Size4-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Typewriter-Regular.woff2`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/fonts/KaTeX_Typewriter-Regular.woff2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/serve/web/vendor/katex/dist/katex.min.css`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/katex.min.css#L1) | UI/Node module for katex min. The exported component/handler is the entry; follow its call sites to learn the state and API contract. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/web/vendor/katex/dist/katex.min.css#L1) |
| [`terminal/serve/web/vendor/katex/dist/katex.min.js`](../../../../OSS/Strata/terminal/serve/web/vendor/katex/dist/katex.min.js#L1) | UI/Node module for katex min. The exported component/handler is the entry; follow its call sites to learn the state and API contract. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/web/vendor/katex/dist/katex.min.js#L1) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
