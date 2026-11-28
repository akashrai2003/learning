# Engine sycl probes

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 9 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine sycl probes**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 9. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine sycl interfaces](./engine-sycl-interfaces.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/sycl/probe/alias_scan.cpp`](../../../../OSS/Strata/engine/sycl/probe/alias_scan.cpp#L11-L21) | Native implementation for alias scan. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: alias_scan: allocate device buffers of assorted sizes, keep them, and run strata::arena_alias_check on each: where does. Key declarations: main. | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/alias_scan.cpp#L11-L21) |
| [`engine/sycl/probe/arena_rw.cpp`](../../../../OSS/Strata/engine/sycl/probe/arena_rw.cpp#L14-L24) | Native implementation for arena rw. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: arena_rw: does a big device arena keep what is copied into it?. Key declarations: pat, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/arena_rw.cpp#L20-L23). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/arena_rw.cpp#L14-L24) |
| [`engine/sycl/probe/doorbell_store.cpp`](../../../../OSS/Strata/engine/sycl/probe/doorbell_store.cpp#L15-L25) | Native implementation for doorbell store. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: doorbell_store: does the host see a device's store to host USM while the kernel is still running?. Key declarations: main. | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/doorbell_store.cpp#L15-L25) |
| [`engine/sycl/probe/fp64_cost.cpp`](../../../../OSS/Strata/engine/sycl/probe/fp64_cost.cpp#L13-L23) | Native implementation for fp64 cost. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: fp64_cost: what does FP64 (emulated on Arc Alchemist and Battlemage) cost in the engine's small reduction kernels?. Key declarations: us_per_launch, l2norm, silu. Additional declarations: [`l2norm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/fp64_cost.cpp#L23-L26); [`silu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/fp64_cost.cpp#L38-L41); [`sampler_tail`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/fp64_cost.cpp#L50-L53). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/fp64_cost.cpp#L13-L23) |
| [`engine/sycl/probe/gemm_launch.cpp`](../../../../OSS/Strata/engine/sycl/probe/gemm_launch.cpp#L14-L24) | Native implementation for gemm launch. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: gemm_launch: what does one expert-sized FP16 GEMM (oneMKL, half in, float out) cost back to back, by row count?. Key declarations: main, Shape. Additional declarations: [`Shape`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/gemm_launch.cpp#L18-L21). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/gemm_launch.cpp#L14-L24) |
| [`engine/sycl/probe/gemm_vary.cpp`](../../../../OSS/Strata/engine/sycl/probe/gemm_vary.cpp#L12-L22) | Native implementation for gemm vary. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: gemm_vary: the expert GEMMs of a prompt see a different row count every call. Key declarations: main, Shape. Additional declarations: [`Shape`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/gemm_vary.cpp#L21-L24). | [`L12–L22`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/gemm_vary.cpp#L12-L22) |
| [`engine/sycl/probe/launch_cost.cpp`](../../../../OSS/Strata/engine/sycl/probe/launch_cost.cpp#L11-L21) | Native implementation for launch cost. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: launch_cost: host time per submission on an in-order queue (empty-ish kernel), with and without queue profiling, and with. Key declarations: per_call_us, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/launch_cost.cpp#L23-L26). | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/launch_cost.cpp#L11-L21) |
| [`engine/sycl/probe/payload_pairs.cpp`](../../../../OSS/Strata/engine/sycl/probe/payload_pairs.cpp#L11-L21) | Native implementation for payload pairs. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Test paired mapped transfers, odd tails, unaligned scalar fallback, and. Key declarations: main. | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/payload_pairs.cpp#L11-L21) |
| [`engine/sycl/probe/router_fast.cpp`](../../../../OSS/Strata/engine/sycl/probe/router_fast.cpp#L14-L24) | Native implementation for router fast. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Compare all output bits against the existing router, including ties, NaN. Key declarations: compare, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/router_fast.cpp#L67-L70). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/probe/router_fast.cpp#L14-L24) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
