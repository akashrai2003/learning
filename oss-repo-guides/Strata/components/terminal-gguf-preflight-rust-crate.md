# Terminal gguf preflight rust crate

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal gguf preflight rust crate**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .rs: 2, [no extension]: 1, .lock: 1, .toml: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/crates/strata-gguf-preflight/.gitignore`](../../../../OSS/Strata/terminal/crates/strata-gguf-preflight/.gitignore#L1) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/.gitignore#L1) |
| [`terminal/crates/strata-gguf-preflight/Cargo.lock`](../../../../OSS/Strata/terminal/crates/strata-gguf-preflight/Cargo.lock#L1-L7) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L7`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/Cargo.lock#L1-L7) |
| [`terminal/crates/strata-gguf-preflight/Cargo.toml`](../../../../OSS/Strata/terminal/crates/strata-gguf-preflight/Cargo.toml#L1-L9) | Configuration/build metadata for Cargo. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L9`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/Cargo.toml#L1-L9) |
| [`terminal/crates/strata-gguf-preflight/src/lib.rs`](../../../../OSS/Strata/terminal/crates/strata-gguf-preflight/src/lib.rs#L25-L35) | Native implementation for lib. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Bounded, constant-memory read of GGUF v3 metadata needed for Strata import preview. Key declarations: new, fmt, to_json. Additional declarations: [`fmt`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/src/lib.rs#L34-L37); [`to_json`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/src/lib.rs#L58-L61); [`opt_str`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/src/lib.rs#L59-L62). | [`L25–L35`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/src/lib.rs#L25-L35) |
| [`terminal/crates/strata-gguf-preflight/src/main.rs`](../../../../OSS/Strata/terminal/crates/strata-gguf-preflight/src/main.rs#L13-L23) | Native implementation for main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: strata-gguf-preflight --strata-protocol 1 inspect <shard.gguf>: the native-helper contract of strata_control/native_helpers.py. Key declarations: main, inspect_metadata. Additional declarations: [`inspect_metadata`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/src/main.rs#L19-L22). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/crates/strata-gguf-preflight/src/main.rs#L13-L23) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
