# Engine kernels hip implementations

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine kernels hip implementations**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cu: 3. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Engine quant interfaces](./engine-quant-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/kernels/hip/hip_unsloth_dp4a.cu`](../../../../OSS/Strata/engine/src/kernels/hip/hip_unsloth_dp4a.cu#L29-L39) | GPU implementation or platform kernel for hip unsloth dp4a. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: Copyright (c) 2026 Strata contributors. Key declarations: hip_k_scale_min, HipSplit, load. Additional declarations: [`HipSplit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_dp4a.cu#L47-L50); [`load`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_dp4a.cu#L59-L62); [`apply`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_dp4a.cu#L78-L81). | [`L29–L39`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_dp4a.cu#L29-L39) |
| [`engine/src/kernels/hip/hip_unsloth_verify.cu`](../../../../OSS/Strata/engine/src/kernels/hip/hip_unsloth_verify.cu#L40-L50) | GPU implementation or platform kernel for hip unsloth verify. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: Copyright (c) 2026 Strata contributors. Key declarations: type_name, f32_to_f16_bits, f16_bits_to_f32. Additional declarations: [`f32_to_f16_bits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_verify.cu#L54-L57); [`f16_bits_to_f32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_verify.cu#L60-L63); [`f32_to_bf16_bits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_verify.cu#L65-L68). | [`L40–L50`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_verify.cu#L40-L50) |
| [`engine/src/kernels/hip/hip_unsloth_wmma.cu`](../../../../OSS/Strata/engine/src/kernels/hip/hip_unsloth_wmma.cu#L30-L40) | GPU implementation or platform kernel for hip unsloth wmma. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: Copyright (c) 2026 Strata contributors. Key declarations: hip_device_is_wmma, constexpr, hip_wmma_device_available. Additional declarations: [`constexpr`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_wmma.cu#L463-L466); [`hip_wmma_device_available`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_wmma.cu#L710-L713); [`hip_exp8_auto_enabled`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_wmma.cu#L716-L719). | [`L30–L40`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/hip/hip_unsloth_wmma.cu#L30-L40) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
