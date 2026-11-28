# Terminal data tokenizer and lookup fixtures

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 13 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal data tokenizer and lookup fixtures**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .bin: 9, .json: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/data/draft_vocab.bin`](../../../../OSS/Strata/terminal/data/draft_vocab.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/draft_vocab_arabic.bin`](../../../../OSS/Strata/terminal/data/draft_vocab_arabic.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/draft_vocab_cyrillic.bin`](../../../../OSS/Strata/terminal/data/draft_vocab_cyrillic.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/draft_vocab_en.bin`](../../../../OSS/Strata/terminal/data/draft_vocab_en.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/draft_vocab_fr.bin`](../../../../OSS/Strata/terminal/data/draft_vocab_fr.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/draft_vocab_latin.bin`](../../../../OSS/Strata/terminal/data/draft_vocab_latin.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/expert-profile-coder.bin`](../../../../OSS/Strata/terminal/data/expert-profile-coder.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/expert-profile-sycl.bin`](../../../../OSS/Strata/terminal/data/expert-profile-sycl.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/expert-profile.bin`](../../../../OSS/Strata/terminal/data/expert-profile.bin) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`terminal/data/gguf_fingerprints.json`](../../../../OSS/Strata/terminal/data/gguf_fingerprints.json#L1-L11) | Configuration/build metadata for gguf fingerprints. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/gguf_fingerprints.json#L1-L11) |
| [`terminal/data/hy4-sources.json`](../../../../OSS/Strata/terminal/data/hy4-sources.json#L1-L9) | Configuration/build metadata for hy4 sources. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L9`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/hy4-sources.json#L1-L9) |
| [`terminal/data/inkling-sources.json`](../../../../OSS/Strata/terminal/data/inkling-sources.json#L1-L6) | Configuration/build metadata for inkling sources. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L6`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/inkling-sources.json#L1-L6) |
| [`terminal/data/settings-register.json`](../../../../OSS/Strata/terminal/data/settings-register.json#L1-L11) | Configuration/build metadata for settings register. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/data/settings-register.json#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
