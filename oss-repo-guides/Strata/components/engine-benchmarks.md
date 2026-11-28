# Engine benchmarks

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine benchmarks**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 4, .cu: 1, .py: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine kernel api contracts](./engine-kernel-api-contracts.md)
- [Engine prefill interfaces](./engine-prefill-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/bench/gdn_chunk_bench.cpp`](../../../../OSS/Strata/engine/bench/gdn_chunk_bench.cpp#L29-L39) | Test/probe/fixture for gdn chunk. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: bench/gdn_chunk_bench.cpp - v100/gdn-chunk: the chunked GDN prompt recurrence against the token recurrence,. Key declarations: check, Rng, uni. Additional declarations: [`Rng`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gdn_chunk_bench.cpp#L36-L39); [`uni`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gdn_chunk_bench.cpp#L38-L41); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gdn_chunk_bench.cpp#L70-L73). | [`L29–L39`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gdn_chunk_bench.cpp#L29-L39) |
| [`engine/bench/gfx906_qsa_query_swizzle_probe.cpp`](../../../../OSS/Strata/engine/bench/gfx906_qsa_query_swizzle_probe.cpp#L35-L45) | Native implementation for gfx906 qsa query swizzle probe. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Standalone HIP INT8 QSA query-LDS-swizzle component probe. Key declarations: ck, Rng, next. Additional declarations: [`Rng`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gfx906_qsa_query_swizzle_probe.cpp#L45-L48); [`next`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gfx906_qsa_query_swizzle_probe.cpp#L47-L50); [`below`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gfx906_qsa_query_swizzle_probe.cpp#L53-L56). | [`L35–L45`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/gfx906_qsa_query_swizzle_probe.cpp#L35-L45) |
| [`engine/bench/micro/cuda_callback_affinity.cpp`](../../../../OSS/Strata/engine/bench/micro/cuda_callback_affinity.cpp#L15-L25) | Native implementation for cuda callback affinity. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Linux/x86 CUDA reproducer for #1975. Key declarations: State, callback, check. Additional declarations: [`callback`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/cuda_callback_affinity.cpp#L20-L23); [`check`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/cuda_callback_affinity.cpp#L26-L29); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/cuda_callback_affinity.cpp#L33-L36). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/cuda_callback_affinity.cpp#L15-L25) |
| [`engine/bench/micro/fusions_parity.cu`](../../../../OSS/Strata/engine/bench/micro/fusions_parity.cu#L39-L49) | Test/probe/fixture for fusions. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/fusions_parity.cpp - the V100 fusion work against its own unfused pipeline, BITWISE, plus. Key declarations: ck, dalloc, up. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/fusions_parity.cu#L42-L45); [`up`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/fusions_parity.cu#L48-L51); [`down`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/fusions_parity.cu#L51-L54). | [`L39–L49`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/micro/fusions_parity.cu#L39-L49) |
| [`engine/bench/qsa_prompt_attn_sm70_bench.cpp`](../../../../OSS/Strata/engine/bench/qsa_prompt_attn_sm70_bench.cpp#L27-L37) | Test/probe/fixture for qsa prompt attn sm70. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: bench/qsa_prompt_attn_sm70_bench.cpp - the Volta (sm_70) prompt attention against the FP32 kernel it replaces. Key declarations: ck, up, f2h. Additional declarations: [`up`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/qsa_prompt_attn_sm70_bench.cpp#L30-L33); [`f2h`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/qsa_prompt_attn_sm70_bench.cpp#L36-L39); [`time_ms`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/qsa_prompt_attn_sm70_bench.cpp#L111-L114). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/qsa_prompt_attn_sm70_bench.cpp#L27-L37) |
| [`engine/bench/test_gfx906_qsa_query_swizzle_guard.py`](../../../../OSS/Strata/engine/bench/test_gfx906_qsa_query_swizzle_guard.py#L34-L44) | Test/probe/fixture for gfx906 qsa query swizzle guard. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Compile the production host guard with mock HIP calls; no GPU or HIP SDK needed. Key declarations: hipDeviceProp_t, Mock, hipGetDevice. Additional declarations: [`Mock`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/test_gfx906_qsa_query_swizzle_guard.py#L35-L38); [`hipGetDevice`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/test_gfx906_qsa_query_swizzle_guard.py#L40-L43); [`hipGetDeviceProperties`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/test_gfx906_qsa_query_swizzle_guard.py#L45-L48). | [`L34–L44`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/bench/test_gfx906_qsa_query_swizzle_guard.py#L34-L44) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
