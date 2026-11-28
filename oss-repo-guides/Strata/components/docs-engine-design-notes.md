# Engine design notes and measured feature studies

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 16 assigned tracked paths.

## Responsibility and call path

Engine design notes and measured feature studies

These papers and feature notes explain individual engine mechanisms such as KV, batching, experts, prefill, speculative paths, and kernel variants. Treat each as a design hypothesis or scoped result, then follow linked source and tests in the current checkout.

**File mix:** .md: 16. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`docs/BATCHED_DMA.md`](../../../../OSS/Strata/docs/BATCHED_DMA.md#L1-L11) | Documentation for BATCHED DMA. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/BATCHED_DMA.md#L1-L11) |
| [`docs/BATCHING.md`](../../../../OSS/Strata/docs/BATCHING.md#L1-L11) | Documentation for BATCHING. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/BATCHING.md#L1-L11) |
| [`docs/DISJOINT_EXPERT_CACHE.md`](../../../../OSS/Strata/docs/DISJOINT_EXPERT_CACHE.md#L1-L11) | Documentation for DISJOINT EXPERT CACHE. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DISJOINT_EXPERT_CACHE.md#L1-L11) |
| [`docs/EXCHANGE_ROTATION.md`](../../../../OSS/Strata/docs/EXCHANGE_ROTATION.md#L1-L11) | Documentation for EXCHANGE ROTATION. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/EXCHANGE_ROTATION.md#L1-L11) |
| [`docs/EXPERTDEC.md`](../../../../OSS/Strata/docs/EXPERTDEC.md#L1-L11) | Documentation for EXPERTDEC. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/EXPERTDEC.md#L1-L11) |
| [`docs/GDN_CONTRACT.md`](../../../../OSS/Strata/docs/GDN_CONTRACT.md#L1-L11) | Documentation for GDN CONTRACT. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/GDN_CONTRACT.md#L1-L11) |
| [`docs/INKLING_SM120.md`](../../../../OSS/Strata/docs/INKLING_SM120.md#L1-L11) | Documentation for INKLING SM120. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/INKLING_SM120.md#L1-L11) |
| [`docs/INKLING_TURBO.md`](../../../../OSS/Strata/docs/INKLING_TURBO.md#L1-L11) | Documentation for INKLING TURBO. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/INKLING_TURBO.md#L1-L11) |
| [`docs/KVA.md`](../../../../OSS/Strata/docs/KVA.md#L1-L11) | Documentation for KVA. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/KVA.md#L1-L11) |
| [`docs/KV_PREFETCH.md`](../../../../OSS/Strata/docs/KV_PREFETCH.md#L1-L11) | Documentation for KV PREFETCH. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/KV_PREFETCH.md#L1-L11) |
| [`docs/LOGIT_BIAS.md`](../../../../OSS/Strata/docs/LOGIT_BIAS.md#L1-L11) | Documentation for LOGIT BIAS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/LOGIT_BIAS.md#L1-L11) |
| [`docs/MESSAGE_BOUNDARY_CACHE.md`](../../../../OSS/Strata/docs/MESSAGE_BOUNDARY_CACHE.md#L1-L11) | Documentation for MESSAGE BOUNDARY CACHE. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/MESSAGE_BOUNDARY_CACHE.md#L1-L11) |
| [`docs/MMVQ_IL_TABLE.md`](../../../../OSS/Strata/docs/MMVQ_IL_TABLE.md#L38-L48) | Documentation for MMVQ IL TABLE. Its headings organize the contract or experiment; compare claims to code and revision context. Key declarations: that. | [`L38–L48`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/MMVQ_IL_TABLE.md#L38-L48) |
| [`docs/PREFILL_HEAD_ALIAS.md`](../../../../OSS/Strata/docs/PREFILL_HEAD_ALIAS.md#L1-L11) | Documentation for PREFILL HEAD ALIAS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/PREFILL_HEAD_ALIAS.md#L1-L11) |
| [`docs/PROMPT_CACHE_TAIL.md`](../../../../OSS/Strata/docs/PROMPT_CACHE_TAIL.md#L1-L11) | Documentation for PROMPT CACHE TAIL. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/PROMPT_CACHE_TAIL.md#L1-L11) |
| [`docs/QSAROWS.md`](../../../../OSS/Strata/docs/QSAROWS.md#L1-L11) | Documentation for QSAROWS. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/QSAROWS.md#L1-L11) |

## Study exercise

Pick a design note and map its terminology to one current implementation, one test, and one benchmark or explicitly note the missing evidence.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
