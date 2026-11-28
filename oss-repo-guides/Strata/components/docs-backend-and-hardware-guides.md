# Backend-specific hardware/build guidance

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 15 assigned tracked paths.

## Responsibility and call path

Backend-specific hardware/build guidance

Backend guides describe distinct constraints for NVIDIA/CUDA, AMD/HIP, Intel/SYCL, and Apple/Metal, plus selected machines. Source trees and release packaging can differ, so tie a claim to backend build files and a checked release.

**File mix:** .md: 15. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine build targets and backend boundaries](./engine-build-and-target-map.md)
- [SYCL backend build and porting boundary](./engine-sycl-build-and-port.md)
- [Metal backend setup and build boundary](./engine-metal-build-and-setup.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`docs/AMD_HIP.md`](../../../../OSS/Strata/docs/AMD_HIP.md#L430-L440) | Documentation for AMD HIP. Its headings organize the contract or experiment; compare claims to code and revision context. Key declarations: of. | [`L430–L440`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/AMD_HIP.md#L430-L440) |
| [`docs/AMD_HIP_PERFORMANCE.md`](../../../../OSS/Strata/docs/AMD_HIP_PERFORMANCE.md#L1-L11) | Documentation for AMD HIP PERFORMANCE. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/AMD_HIP_PERFORMANCE.md#L1-L11) |
| [`docs/DEEPSEEK_MAC.md`](../../../../OSS/Strata/docs/DEEPSEEK_MAC.md#L1-L5) | Documentation for DEEPSEEK MAC. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DEEPSEEK_MAC.md#L1-L5) |
| [`docs/DGX_SPARK_LINUX.md`](../../../../OSS/Strata/docs/DGX_SPARK_LINUX.md#L1-L11) | Documentation for DGX SPARK LINUX. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DGX_SPARK_LINUX.md#L1-L11) |
| [`docs/INTEL.md`](../../../../OSS/Strata/docs/INTEL.md#L1-L11) | Documentation for INTEL. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/INTEL.md#L1-L11) |
| [`docs/INTEL_ARC.md`](../../../../OSS/Strata/docs/INTEL_ARC.md#L1-L11) | Documentation for INTEL ARC. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/INTEL_ARC.md#L1-L11) |
| [`docs/INTEL_INT8_EXPERTS.md`](../../../../OSS/Strata/docs/INTEL_INT8_EXPERTS.md#L1-L11) | Documentation for INTEL INT8 EXPERTS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/INTEL_INT8_EXPERTS.md#L1-L11) |
| [`docs/MAC.md`](../../../../OSS/Strata/docs/MAC.md#L1-L11) | Documentation for MAC. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/MAC.md#L1-L11) |
| [`docs/MULTI_GPU.md`](../../../../OSS/Strata/docs/MULTI_GPU.md#L1-L11) | Documentation for MULTI GPU. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/MULTI_GPU.md#L1-L11) |
| [`docs/NVIDIA_V100.md`](../../../../OSS/Strata/docs/NVIDIA_V100.md#L1-L11) | Documentation for NVIDIA V100. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/NVIDIA_V100.md#L1-L11) |
| [`docs/OLDER_GPUS.md`](../../../../OSS/Strata/docs/OLDER_GPUS.md#L1-L11) | Documentation for OLDER GPUS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/OLDER_GPUS.md#L1-L11) |
| [`docs/RESEARCH_RUNS.md`](../../../../OSS/Strata/docs/RESEARCH_RUNS.md#L1-L11) | Documentation for RESEARCH RUNS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/RESEARCH_RUNS.md#L1-L11) |
| [`docs/SECOND_GPU.md`](../../../../OSS/Strata/docs/SECOND_GPU.md#L1-L11) | Documentation for SECOND GPU. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/SECOND_GPU.md#L1-L11) |
| [`docs/STRIX_HALO.md`](../../../../OSS/Strata/docs/STRIX_HALO.md#L1-L11) | Documentation for STRIX HALO. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/STRIX_HALO.md#L1-L11) |
| [`docs/STRIX_HALO_WINDOWS.md`](../../../../OSS/Strata/docs/STRIX_HALO_WINDOWS.md#L1-L11) | Documentation for STRIX HALO WINDOWS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/STRIX_HALO_WINDOWS.md#L1-L11) |

## Study exercise

Compare two backend guides: identify common engine APIs, distinct build paths, and a capability claim that needs hardware confirmation.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
