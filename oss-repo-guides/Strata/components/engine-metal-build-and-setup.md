# Metal backend setup and build boundary

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

Metal backend setup and build boundary

Metal has an Apple-specific build and setup path. The build scripts select platform/toolchain resources; the runtime and kernel groups live in adjacent pages. Do not infer Metal parity from common headers alone.

**File mix:** .txt: 1, .py: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)
- [Source installer, model catalog, and orchestration](./terminal-source-setup-and-model-catalog.md)
- [Control hardware discovery and resource-fit planning](./terminal-control-hardware-and-resource-planning.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/metal/CMakeLists.txt`](../../../../OSS/Strata/engine/metal/CMakeLists.txt#L1-L11) | Supporting file for CMake Lists. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/CMakeLists.txt#L1-L11) |
| [`engine/metal/setup_mac.py`](../../../../OSS/Strata/engine/metal/setup_mac.py#L67-L77) | Python module/tool for setup mac. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: setup.py on a Mac: Apple Silicon, the Metal engine (metal/), built from source on the Mac. Key declarations: model_shard_names, shard_sha, metal_cpp. Additional declarations: [`shard_sha`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/setup_mac.py#L79-L82); [`metal_cpp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/setup_mac.py#L85-L88); [`tool`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/setup_mac.py#L103-L106). | [`L67–L77`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/metal/setup_mac.py#L67-L77) |

## Study exercise

Trace one Metal setup invocation into the generated build configuration and identify a platform probe that can reject an unsupported environment.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
