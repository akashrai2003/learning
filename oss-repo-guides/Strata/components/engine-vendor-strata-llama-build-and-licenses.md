# Engine vendor strata llama build and licenses

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 14 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine vendor strata llama build and licenses**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cmake: 11, .in: 2, [no extension]: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/third_party/strata-llama/cmake/arm64-apple-clang.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/arm64-apple-clang.cmake#L1-L11) | Configuration/build metadata for arm64 apple clang. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/arm64-apple-clang.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/arm64-linux-clang.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/arm64-linux-clang.cmake#L1-L11) | Configuration/build metadata for arm64 linux clang. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/arm64-linux-clang.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/arm64-windows-llvm.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/arm64-windows-llvm.cmake#L1-L11) | Configuration/build metadata for arm64 windows llvm. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/arm64-windows-llvm.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/arm64-windows-msvc-cuda.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/arm64-windows-msvc-cuda.cmake#L1-L11) | Configuration/build metadata for arm64 windows msvc cuda. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/arm64-windows-msvc-cuda.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/build-info.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/build-info.cmake#L6-L16) | Configuration/build metadata for build info. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L6–L16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/build-info.cmake#L6-L16) |
| [`engine/third_party/strata-llama/cmake/common.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/common.cmake#L30-L40) | Configuration/build metadata for common. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L30–L40`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/common.cmake#L30-L40) |
| [`engine/third_party/strata-llama/cmake/download-models.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/download-models.cmake#L1-L11) | Configuration/build metadata for download models. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/download-models.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/git-vars.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/git-vars.cmake#L3-L13) | Configuration/build metadata for git vars. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L3–L13`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/git-vars.cmake#L3-L13) |
| [`engine/third_party/strata-llama/cmake/license.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/license.cmake#L1-L11) | Project guidance, provenance, or license text. Use it to establish scope and obligations before treating nearby code as standalone. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/license.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/llama-config.cmake.in`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/llama-config.cmake.in#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/llama-config.cmake.in#L1-L11) |
| [`engine/third_party/strata-llama/cmake/llama.pc.in`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/llama.pc.in#L1-L10) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L10`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/llama.pc.in#L1-L10) |
| [`engine/third_party/strata-llama/cmake/riscv64-spacemit-linux-gnu-gcc.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/riscv64-spacemit-linux-gnu-gcc.cmake#L1-L11) | Configuration/build metadata for riscv64 spacemit linux gnu gcc. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/riscv64-spacemit-linux-gnu-gcc.cmake#L1-L11) |
| [`engine/third_party/strata-llama/cmake/x64-windows-llvm.cmake`](../../../../OSS/Strata/engine/third_party/strata-llama/cmake/x64-windows-llvm.cmake#L1-L5) | Configuration/build metadata for x64 windows llvm. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/cmake/x64-windows-llvm.cmake#L1-L5) |
| [`engine/third_party/strata-llama/licenses/LICENSE-jsonhpp`](../../../../OSS/Strata/engine/third_party/strata-llama/licenses/LICENSE-jsonhpp#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/third_party/strata-llama/licenses/LICENSE-jsonhpp#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
