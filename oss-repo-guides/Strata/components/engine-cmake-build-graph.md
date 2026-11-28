# CMake helper modules and build-time code generation

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 12 assigned tracked paths.

## Responsibility and call path

CMake helper modules and build-time code generation

These helpers set compiler/backend options, collect sources, define link symbols, geometry and vendored targets. Read them through the root target that includes them: CMake snippets may be conditional and should not be described as active on every build.

**File mix:** .cmake: 11, .manifest: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/cmake/backends/cpu.cmake`](../../../../OSS/Strata/engine/cmake/backends/cpu.cmake#L286-L296) | Configuration/build metadata for cpu. The key/value structure controls selection or packaging; trace each important key to its reader. Key declarations: dots, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/cpu.cmake#L287-L290). | [`L286–L296`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/cpu.cmake#L286-L296) |
| [`engine/cmake/backends/cuda.cmake`](../../../../OSS/Strata/engine/cmake/backends/cuda.cmake#L1-L11) | Configuration/build metadata for cuda. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/cuda.cmake#L1-L11) |
| [`engine/cmake/backends/hip.cmake`](../../../../OSS/Strata/engine/cmake/backends/hip.cmake#L1-L11) | Configuration/build metadata for hip. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/hip.cmake#L1-L11) |
| [`engine/cmake/backends/metal.cmake`](../../../../OSS/Strata/engine/cmake/backends/metal.cmake#L1-L11) | Configuration/build metadata for the enclosing subsystem. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/metal.cmake#L1-L11) |
| [`engine/cmake/backends/quant.cmake`](../../../../OSS/Strata/engine/cmake/backends/quant.cmake#L1-L11) | Configuration/build metadata for quant. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/quant.cmake#L1-L11) |
| [`engine/cmake/backends/sycl.cmake`](../../../../OSS/Strata/engine/cmake/backends/sycl.cmake#L1-L11) | Configuration/build metadata for sycl. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/backends/sycl.cmake#L1-L11) |
| [`engine/cmake/hip_backend.cmake`](../../../../OSS/Strata/engine/cmake/hip_backend.cmake#L1-L11) | Configuration/build metadata for hip backend. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/hip_backend.cmake#L1-L11) |
| [`engine/cmake/strata-utf8.manifest`](../../../../OSS/Strata/engine/cmake/strata-utf8.manifest#L1-L9) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L9`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/strata-utf8.manifest#L1-L9) |
| [`engine/cmake/strata_geometry.cmake`](../../../../OSS/Strata/engine/cmake/strata_geometry.cmake#L1-L11) | Configuration/build metadata for strata geometry. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/strata_geometry.cmake#L1-L11) |
| [`engine/cmake/strata_ggml.cmake`](../../../../OSS/Strata/engine/cmake/strata_ggml.cmake#L1-L11) | Configuration/build metadata for strata ggml. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/strata_ggml.cmake#L1-L11) |
| [`engine/cmake/strata_gpu_engine.cmake`](../../../../OSS/Strata/engine/cmake/strata_gpu_engine.cmake#L1-L11) | Configuration/build metadata for strata gpu engine. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/strata_gpu_engine.cmake#L1-L11) |
| [`engine/cmake/strata_symbols.cmake`](../../../../OSS/Strata/engine/cmake/strata_symbols.cmake#L1-L11) | Configuration/build metadata for strata symbols. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/cmake/strata_symbols.cmake#L1-L11) |

## Study exercise

For a selected helper, identify which root option includes it, the targets or definitions it produces, and one build variant where it is skipped.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
