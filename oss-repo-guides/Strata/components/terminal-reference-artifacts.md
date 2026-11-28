# Terminal reference artifacts

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal reference artifacts**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 2, .h: 1, .c: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/ref/load.py`](../../../../OSS/Strata/terminal/ref/load.py#L42-L52) | Python module/tool for load. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: ref/load.py - P1.S4: GGUF -> FP32 tensors on demand, with LAZY per-expert dequantization. Key declarations: _dequant_flat, _bf16_to_f32, _discover_shards. Additional declarations: [`_bf16_to_f32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/load.py#L60-L63); [`_discover_shards`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/load.py#L64-L67); [`Gguf`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/load.py#L108-L111). | [`L42–L52`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/load.py#L42-L52) |
| [`terminal/ref/tqp/gen_table.py`](../../../../OSS/Strata/terminal/ref/tqp/gen_table.py#L1-L11) | Python module/tool for gen table. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Generate tq2t_lut_table.h (the fork's tq2t_lut_f16 as a C array) from the hex copy. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/tqp/gen_table.py#L1-L11) |
| [`terminal/ref/tqp/tq2t_lut_table.h`](../../../../OSS/Strata/terminal/ref/tqp/tq2t_lut_table.h#L1-L11) | Native interface and contract for tq2t lut table. Start at the linked type or function and follow its implementations and callers. Opening note: tq2t_lut_f16: 4096 fp16 bit patterns (the TQ2_T Hyb codebook, 2048 2-D points). | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/tqp/tq2t_lut_table.h#L1-L11) |
| [`terminal/ref/tqp/tqp_ref_c.c`](../../../../OSS/Strata/terminal/ref/tqp/tqp_ref_c.c#L37-L47) | Native implementation for tqp ref. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: tqp_ref_c.c - the fork's CPU TQP5/6/7 dequantiser as a tiny standalone harness. Key declarations: ggml_fp16_to_fp32, tq2t_hyb_index, tqp_state. Additional declarations: [`tq2t_hyb_index`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/tqp/tqp_ref_c.c#L62-L65); [`tqp_state`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/tqp/tqp_ref_c.c#L68-L71); [`tq2t_lut_val`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/tqp/tqp_ref_c.c#L78-L81). | [`L37–L47`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/ref/tqp/tqp_ref_c.c#L37-L47) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
