# Docs media assets

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 18 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **docs media assets**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .svg: 8, .png: 5, .md: 2, .py: 1, [no extension]: 1, .webp: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`docs/media/app-chat.png`](../../../../OSS/Strata/docs/media/app-chat.png) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`docs/media/guess-and-check.svg`](../../../../OSS/Strata/docs/media/guess-and-check.svg#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/guess-and-check.svg#L1-L11) |
| [`docs/media/how-it-works.svg`](../../../../OSS/Strata/docs/media/how-it-works.svg#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/how-it-works.svg#L1-L11) |
| [`docs/media/make_figures.py`](../../../../OSS/Strata/docs/media/make_figures.py#L43-L53) | Python module/tool for make figures. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: docs/media/make_figures.py - the README's "How does it work?" illustrations, in the Strata app's style: its colors (terminal/serve/web/tokens.css), its icons (terminal/serve/web/sp. Key declarations: icon, text, rect. Additional declarations: [`text`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/make_figures.py#L49-L52); [`rect`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/make_figures.py#L54-L57); [`svg`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/make_figures.py#L58-L61). | [`L43–L53`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/make_figures.py#L43-L53) |
| [`docs/media/models/LICENSE`](../../../../OSS/Strata/docs/media/models/LICENSE#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/models/LICENSE#L1-L11) |
| [`docs/media/models/README.md`](../../../../OSS/Strata/docs/media/models/README.md#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/models/README.md#L1-L11) |
| [`docs/media/models/hunyuan.svg`](../../../../OSS/Strata/docs/media/models/hunyuan.svg#L1) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/models/hunyuan.svg#L1) |
| [`docs/media/models/qwen.svg`](../../../../OSS/Strata/docs/media/models/qwen.svg#L1) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/models/qwen.svg#L1) |
| [`docs/media/models/thinking-machines-white.png`](../../../../OSS/Strata/docs/media/models/thinking-machines-white.png) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`docs/media/models/thinking-machines.png`](../../../../OSS/Strata/docs/media/models/thinking-machines.png) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`docs/media/pagoda-preview.webp`](../../../../OSS/Strata/docs/media/pagoda-preview.webp) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`docs/media/runpagoda.png`](../../../../OSS/Strata/docs/media/runpagoda.png) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`docs/media/sponsors/README.md`](../../../../OSS/Strata/docs/media/sponsors/README.md#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/sponsors/README.md#L1-L11) |
| [`docs/media/sponsors/linger-logo-color.svg`](../../../../OSS/Strata/docs/media/sponsors/linger-logo-color.svg#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/sponsors/linger-logo-color.svg#L1-L11) |
| [`docs/media/sponsors/linger-logo-white.svg`](../../../../OSS/Strata/docs/media/sponsors/linger-logo-white.svg#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/sponsors/linger-logo-white.svg#L1-L11) |
| [`docs/media/sponsors/olares-logo-color.svg`](../../../../OSS/Strata/docs/media/sponsors/olares-logo-color.svg#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/sponsors/olares-logo-color.svg#L1-L11) |
| [`docs/media/sponsors/olares-logo-white.svg`](../../../../OSS/Strata/docs/media/sponsors/olares-logo-white.svg#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/media/sponsors/olares-logo-white.svg#L1-L11) |
| [`docs/media/terminal-monitor.png`](../../../../OSS/Strata/docs/media/terminal-monitor.png) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
