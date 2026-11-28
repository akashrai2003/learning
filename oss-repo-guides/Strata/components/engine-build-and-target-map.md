# Engine build targets and backend boundaries

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

Engine build targets and backend boundaries

The root CMake file selects CPU, CUDA/HIP, SYCL, and Metal build shapes and wires the executables. Follow its early backend selection before treating a directory as part of one universal binary. Start at the build options, then follow target sources into `cmake/strata_gpu_engine.cmake`; do not infer a backend build by reading only one CMake file.

**File mix:** .txt: 1, .json: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/CMakeLists.txt`](../../../../OSS/Strata/engine/CMakeLists.txt#L1-L11) | Supporting file for CMake Lists. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/CMakeLists.txt#L1-L11) |
| [`engine/CMakePresets.json`](../../../../OSS/Strata/engine/CMakePresets.json#L1-L11) | Configuration/build metadata for CMake Presets. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/CMakePresets.json#L1-L11) |

## Study exercise

Trace one engine executable from CMake target to its `main`, then list the common code and backend-specific code it links.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
