# Engine quantization arm

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine quantization arm**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .inc: 4, .cpp: 2, .hpp: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine quant interfaces](./engine-quant-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/quant/arm/act_neon.cpp`](../../../../OSS/Strata/engine/src/quant/arm/act_neon.cpp#L28-L30) | Native implementation for act neon. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Copyright (c) 2026 Niko1221 and the Strata contributors. Key declarations: neon_act_table. | [`L28–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/act_neon.cpp#L28-L30) |
| [`engine/src/quant/arm/arm_act.inc`](../../../../OSS/Strata/engine/src/quant/arm/arm_act.inc#L9-L19) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. Opening note: Copyright (c) 2026 Niko1221 and the Strata contributors. Key declarations: quantize_q8_0, quantize_q8_1, quantize_q8_K. Additional declarations: [`quantize_q8_1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_act.inc#L49-L52); [`quantize_q8_K`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_act.inc#L90-L93). | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_act.inc#L9-L19) |
| [`engine/src/quant/arm/arm_dots.inc`](../../../../OSS/Strata/engine/src/quant/arm/arm_dots.inc#L7-L17) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. Opening note: arm_dots.inc - ggml's Arm NEON dot products (llama.cpp ggml/src/ggml-cpu/arch/arm/quants.c at 3cf03257f219afbe7334045ff7c6a06ac68c627d,. Key declarations: dot_q2_0_q8_0, dot_q4_0_q8_0, dot_q4_1_q8_1. Additional declarations: [`dot_q4_0_q8_0`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_dots.inc#L84-L87); [`dot_q4_1_q8_1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_dots.inc#L379-L382); [`dot_q5_0_q8_0`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_dots.inc#L540-L543). | [`L7–L17`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_dots.inc#L7-L17) |
| [`engine/src/quant/arm/arm_helpers.inc`](../../../../OSS/Strata/engine/src/quant/arm/arm_helpers.inc#L25-L33) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. Opening note: arm_helpers.inc - the few ggml-cpu helpers the ported NEON code names (ggml/src/ggml-cpu/ggml-cpu-impl.h at 3cf03257f219afbe7334045ff7c6a06ac68c627d,. Key declarations: ggml_nvfp4_dot8. | [`L25–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_helpers.inc#L25-L33) |
| [`engine/src/quant/arm/arm_tables.inc`](../../../../OSS/Strata/engine/src/quant/arm/arm_tables.inc#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. Opening note: arm_tables.inc - ggml's Arm-only tables (arch/arm/quants.c at the pin; MIT, The ggml authors). | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/arm_tables.inc#L1-L11) |
| [`engine/src/quant/arm/dot_neon.cpp`](../../../../OSS/Strata/engine/src/quant/arm/dot_neon.cpp#L23-L33) | Native implementation for dot neon. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: Copyright (c) 2026 Niko1221 and the Strata contributors. Key declarations: dot_q4_K_q8_K_opt, dot_q5_K_q8_K_opt, dot_iq4_xs_q8_K_opt. Additional declarations: [`dot_q5_K_q8_K_opt`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/dot_neon.cpp#L88-L91); [`dot_iq4_xs_q8_K_opt`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/dot_neon.cpp#L164-L167); [`dot_q8_0_q8_0_opt`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/dot_neon.cpp#L212-L215). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/dot_neon.cpp#L23-L33) |
| [`engine/src/quant/arm/tier_common.hpp`](../../../../OSS/Strata/engine/src/quant/arm/tier_common.hpp#L26-L36) | Native interface and contract for tier common. Start at the linked type or function and follow its implementations and callers. Opening note: src/quant/arm/tier_common.hpp - what the Arm tier files of the layer need before they include ggml's ported NEON code (arm_dots.inc, arm_act.inc). Key declarations: h2f, f2h. Additional declarations: [`f2h`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/tier_common.hpp#L31-L34). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/quant/arm/tier_common.hpp#L26-L36) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
