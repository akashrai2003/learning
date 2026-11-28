# SYCL backend build and porting boundary

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

SYCL backend build and porting boundary

SYCL is a distinct engine build tree with its own entry, setup tool, include and source organization. Read its CMake project and Intel setup script before following source; this is not merely a CUDA directory with renamed launch syntax.

**File mix:** [no extension]: 1, .txt: 1, .py: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Server lifecycle, monitoring, and recovery](./terminal-server-monitoring-and-lifecycle.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/sycl/.gitignore`](../../../../OSS/Strata/engine/sycl/.gitignore#L1-L4) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L4`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/.gitignore#L1-L4) |
| [`engine/sycl/CMakeLists.txt`](../../../../OSS/Strata/engine/sycl/CMakeLists.txt#L189-L199) | Supporting file for CMake Lists. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. Key declarations: dots, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/CMakeLists.txt#L190-L193). | [`L189–L199`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/CMakeLists.txt#L189-L199) |
| [`engine/sycl/setup_intel.py`](../../../../OSS/Strata/engine/sycl/setup_intel.py#L70-L80) | Python module/tool for setup intel. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: setup.py for an Intel Arc: upstream's installer, steered onto the SYCL port from outside. Key declarations: level_zero_integrated, is_integrated, intel_devices. Additional declarations: [`is_integrated`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/setup_intel.py#L80-L83); [`intel_devices`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/setup_intel.py#L95-L98); [`intel_gpus`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/setup_intel.py#L131-L134). | [`L70–L80`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/setup_intel.py#L70-L80) |

## Study exercise

Trace a SYCL build command into target creation, device selection, serving assets, and the tests or probes available in this checkout.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
