# Qwen3.6 family engine

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

Qwen3.6 family engine

This family-specific implementation has its own metadata, weights and layer/kernel path alongside the dominant Flash-Next code. Treat family selection and architecture geometry as explicit inputs; do not assume a kernel supported for one family transfers unchanged to the other.

**File mix:** .cpp: 3, .cu: 2, .cuh: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Engine qwen35 interfaces](./engine-qwen35-interfaces.md)
- [Engine prefill interfaces](./engine-prefill-interfaces.md)
- [Engine artifact interfaces](./engine-artifact-interfaces.md)
- [Device discovery and runtime policy](./engine-runtime-device-execution-policy.md)
- [Engine kernels cpu contracts](./engine-kernels-cpu-contracts.md)
- [Expert placement, pinning, and transfers](./engine-runtime-expert-residency-io.md)
- [Engine runtime core](./engine-runtime-core.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/qwen35/q36_engine.cu`](../../../../OSS/Strata/engine/src/qwen35/q36_engine.cu#L92-L102) | GPU implementation or platform kernel for q36 engine. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: src/qwen35/q36_engine.cu - strata-q36: the engine path for Qwen3.6-35B-A3B (GGUF architecture qwen35moe),. Key declarations: ms_since, KvMode, kv_name. Additional declarations: [`KvMode`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_engine.cu#L104-L107); [`kv_name`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_engine.cu#L105-L108); [`kv_row_bytes`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_engine.cu#L109-L112). | [`L92–L102`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_engine.cu#L92-L102) |
| [`engine/src/qwen35/q36_kernels.cuh`](../../../../OSS/Strata/engine/src/qwen35/q36_kernels.cuh#L19-L29) | GPU implementation or platform kernel for q36 kernels. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: q36_kernels.cuh - decode kernels of the Qwen3.6 engine (q36_engine.cu), written to give the SAME BITS as the shared. Key declarations: QB, wsum, wmax. Additional declarations: [`wsum`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_kernels.cuh#L25-L28); [`wmax`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_kernels.cuh#L30-L33); [`sigm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_kernels.cuh#L35-L38). | [`L19–L29`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_kernels.cuh#L19-L29) |
| [`engine/src/qwen35/q36_main.cpp`](../../../../OSS/Strata/engine/src/qwen35/q36_main.cpp#L5) | Native implementation for q36 main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/qwen35/q36_main.cpp - strata-q36: the Qwen3.6 engine path on its own (the same entry point strata switches. Key declarations: main. | [`L5–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_main.cpp#L5) |
| [`engine/src/qwen35/q36_metadata_test.cpp`](../../../../OSS/Strata/engine/src/qwen35/q36_metadata_test.cpp#L26-L36) | Test/probe/fixture for q36 metadata. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: engine/src/qwen35/q36_metadata_test.cpp - #6522 (Ollama-converted qwen35moe GGUF per-layer head_count_kv array. Key declarations: check, TempDir, Kv. Additional declarations: [`TempDir`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_metadata_test.cpp#L34-L37); [`Kv`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_metadata_test.cpp#L47-L50); [`kv_str`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_metadata_test.cpp#L57-L60). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36_metadata_test.cpp#L26-L36) |
| [`engine/src/qwen35/q36ref.cu`](../../../../OSS/Strata/engine/src/qwen35/q36ref.cu#L66-L76) | GPU implementation or platform kernel for q36ref. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: src/qwen35/q36ref.cu - NEW-MODELS-PLAN.md phase T1: the reference path for Qwen3.6-35B-A3B (GGUF architecture. Key declarations: h2f, ld16, scale_min_k4. Additional declarations: [`ld16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36ref.cu#L75-L78); [`scale_min_k4`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36ref.cu#L77-L80); [`deq32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36ref.cu#L88-L91). | [`L66–L76`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/q36ref.cu#L66-L76) |
| [`engine/src/qwen35/sampling_test.cpp`](../../../../OSS/Strata/engine/src/qwen35/sampling_test.cpp#L15-L25) | Test/probe/fixture for sampling. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The qwen35 host sampler's penalties (include/strata/qwen35/sampling.hpp), CPU only, no model. Key declarations: check, old_penalties, same_bits. Additional declarations: [`old_penalties`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/sampling_test.cpp#L21-L24); [`same_bits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/sampling_test.cpp#L34-L37); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/sampling_test.cpp#L39-L42). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/qwen35/sampling_test.cpp#L15-L25) |

## Study exercise

Identify family-specific metadata checks, model entry, and sampling tests; compare a common engine interface with a family-only branch.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
