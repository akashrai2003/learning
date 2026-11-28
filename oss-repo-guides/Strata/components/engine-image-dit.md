# Engine image dit

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine image dit**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cu: 3, .cpp: 3, .hpp: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine image interfaces](./engine-image-interfaces.md)
- [Engine hip compat interfaces](./engine-hip-compat-interfaces.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)
- [Engine artifact interfaces](./engine-artifact-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/image/dit/dit_gemm.cu`](../../../../OSS/Strata/engine/src/image/dit/dit_gemm.cu#L21-L31) | GPU implementation or platform kernel for dit gemm. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: src/image/dit/dit_gemm.cu - see include/strata/image/dit_gemm.hpp. Key declarations: rows_to_f16, State, st. Additional declarations: [`State`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/dit_gemm.cu#L29-L32); [`st`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/dit_gemm.cu#L38-L41); [`grow`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/dit_gemm.cu#L43-L46). | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/dit_gemm.cu#L21-L31) |
| [`engine/src/image/dit/qi21_dit.cu`](../../../../OSS/Strata/engine/src/image/dit/qi21_dit.cu#L63-L73) | GPU implementation or platform kernel for qi21 dit. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: src/image/dit/qi21_dit.cu - see include/strata/image/qi21_dit.hpp. Key declarations: W2, Block, Qi21Dit. Additional declarations: [`Block`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit.cu#L69-L72); [`Qi21Dit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit.cu#L79-L82); [`shape_of`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit.cu#L140-L143). | [`L63–L73`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit.cu#L63-L73) |
| [`engine/src/image/dit/qi21_dit_step_main.cpp`](../../../../OSS/Strata/engine/src/image/dit/qi21_dit_step_main.cpp#L28-L38) | Native implementation for qi21 dit step main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/dit/qi21_dit_step_main.cpp - test program strata-dit-step (not shipped): one Qwen-Image-2.1 DiT step in. Key declarations: read_f32, read_shape, main. Additional declarations: [`read_shape`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit_step_main.cpp#L37-L40); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit_step_main.cpp#L47-L50). | [`L28–L38`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_dit_step_main.cpp#L28-L38) |
| [`engine/src/image/dit/qi21_kernels.cu`](../../../../OSS/Strata/engine/src/image/dit/qi21_kernels.cu#L32-L42) | GPU implementation or platform kernel for qi21 kernels. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: src/image/dit/qi21_kernels.cu - see qi21_kernels.hpp. Key declarations: qi_put, qi_block_sum, k_swiglu. Additional declarations: [`qi_block_sum`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_kernels.cu#L35-L38); [`k_swiglu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_kernels.cu#L126-L129); [`qi_ld16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_kernels.cu#L196-L199). | [`L32–L42`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_kernels.cu#L32-L42) |
| [`engine/src/image/dit/qi21_kernels.hpp`](../../../../OSS/Strata/engine/src/image/dit/qi21_kernels.hpp#L1-L11) | Native interface and contract for qi21 kernels. Start at the linked type or function and follow its implementations and callers. Opening note: src/image/dit/qi21_kernels.hpp - the Qwen-Image-2.1 DiT's element-wise and attention kernels (src/image/dit. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_kernels.hpp#L1-L11) |
| [`engine/src/image/dit/qi21_rope.cpp`](../../../../OSS/Strata/engine/src/image/dit/qi21_rope.cpp#L12-L22) | Native implementation for qi21 rope. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/dit/qi21_rope.cpp - see include/strata/image/qi21_rope.hpp. Key declarations: rope_frequencies, qi21_positions, qi21_rope_table. Additional declarations: [`qi21_positions`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_rope.cpp#L29-L32); [`qi21_rope_table`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_rope.cpp#L46-L49). | [`L12–L22`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_rope.cpp#L12-L22) |
| [`engine/src/image/dit/qi21_rope_main.cpp`](../../../../OSS/Strata/engine/src/image/dit/qi21_rope_main.cpp#L8-L18) | Native implementation for qi21 rope main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/dit/qi21_rope_main.cpp - test program strata-dit-rope (not shipped): writes our RoPE table for a picture. Key declarations: main. | [`L8–L18`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/dit/qi21_rope_main.cpp#L8-L18) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
