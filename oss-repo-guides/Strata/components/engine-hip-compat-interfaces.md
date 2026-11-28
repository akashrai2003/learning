# Engine hip compat interfaces

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine hip compat interfaces**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .h: 5, .hpp: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/include/strata/hip_compat/cublas_v2.h`](../../../../OSS/Strata/engine/include/strata/hip_compat/cublas_v2.h#L26-L36) | Native interface and contract for cublas v2. Start at the linked type or function and follow its implementations and callers. Key declarations: cublasSetMathMode. | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cublas_v2.h#L26-L36) |
| [`engine/include/strata/hip_compat/cuda_fp16.h`](../../../../OSS/Strata/engine/include/strata/hip_compat/cuda_fp16.h#L1-L2) | Native interface and contract for cuda fp16. Start at the linked type or function and follow its implementations and callers. | [`L1–L2`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cuda_fp16.h#L1-L2) |
| [`engine/include/strata/hip_compat/cuda_runtime.h`](../../../../OSS/Strata/engine/include/strata/hip_compat/cuda_runtime.h#L131-L141) | Native interface and contract for cuda runtime. Start at the linked type or function and follow its implementations and callers. Key declarations: mapped_coherent_enabled, host_alloc, malloc_host. Additional declarations: [`host_alloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cuda_runtime.h#L139-L142); [`malloc_host`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cuda_runtime.h#L151-L154); [`cudaFuncSetAttribute`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cuda_runtime.h#L157-L160). | [`L131–L141`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cuda_runtime.h#L131-L141) |
| [`engine/include/strata/hip_compat/cuda_runtime_api.h`](../../../../OSS/Strata/engine/include/strata/hip_compat/cuda_runtime_api.h#L1-L2) | Native interface and contract for cuda runtime api. Start at the linked type or function and follow its implementations and callers. | [`L1–L2`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/cuda_runtime_api.h#L1-L2) |
| [`engine/include/strata/hip_compat/intrinsics.hpp`](../../../../OSS/Strata/engine/include/strata/hip_compat/intrinsics.hpp#L12-L22) | Native interface and contract for intrinsics. Start at the linked type or function and follow its implementations and callers. Key declarations: signed_byte, dp4a, byte_perm. Additional declarations: [`dp4a`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/intrinsics.hpp#L18-L21); [`byte_perm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/intrinsics.hpp#L63-L66); [`vsub4`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/intrinsics.hpp#L75-L78). | [`L12–L22`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/intrinsics.hpp#L12-L22) |
| [`engine/include/strata/hip_compat/math_constants.h`](../../../../OSS/Strata/engine/include/strata/hip_compat/math_constants.h#L1-L4) | Native interface and contract for math constants. Start at the linked type or function and follow its implementations and callers. | [`L1–L4`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/hip_compat/math_constants.h#L1-L4) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
