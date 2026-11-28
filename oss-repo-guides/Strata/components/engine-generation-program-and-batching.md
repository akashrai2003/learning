# Generation driver, batching, and request scheduling

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 9 assigned tracked paths.

## Responsibility and call path

Generation driver, batching, and request scheduling

`generate.cpp` is the integration point that selects the execution path and composes GPU layers, CPU experts, KV, sampling, cache state, and optional speculative decoding. The supporting program module owns smaller decisions such as batch grouping, splitting, prefill planning, and adaptive scheduling. Read from `engine_main` into one ordinary token loop, then trace one optional branch.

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

- [Prompt prefill and fused math](./engine-prompt-prefill.md)
- [Expert placement, pinning, and transfers](./engine-runtime-expert-residency-io.md)
- [KV state and speculative decode runtime](./engine-runtime-kv-and-speculation.md)
- [Speculative draft, verify, and acceptance](./engine-speculative-decoding.md)
- [Engine test engine integration and harness](./engine-test-engine-integration-and-harness.md)
- [Engine program interfaces](./engine-program-interfaces.md)
- [Device discovery and runtime policy](./engine-runtime-device-execution-policy.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/program/adapt_decay_test.cpp`](../../../../OSS/Strata/engine/src/program/adapt_decay_test.cpp#L15-L25) | Test/probe/fixture for adapt decay. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: --adapt-decay validation (include/strata/program/adapt_decay.hpp), CPU only, no model (#1284). Key declarations: check, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/adapt_decay_test.cpp#L21-L24). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/adapt_decay_test.cpp#L15-L25) |
| [`engine/src/program/batch_groups_test.cpp`](../../../../OSS/Strata/engine/src/program/batch_groups_test.cpp#L21-L31) | Test/probe/fixture for batch groups. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/program/batch_groups_test.cpp - how many pipelined slot groups --batch runs with (header-only, CPU). Key declarations: check, in, main. Additional declarations: [`in`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/batch_groups_test.cpp#L25-L28); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/batch_groups_test.cpp#L33-L36). | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/batch_groups_test.cpp#L21-L31) |
| [`engine/src/program/bdone_drafts_test.cpp`](../../../../OSS/Strata/engine/src/program/bdone_drafts_test.cpp#L11-L21) | Test/probe/fixture for bdone drafts. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/program/bdone_drafts_test.cpp - the draft counters of a --batch slot in its BDONE line (#5890; header-only, CPU). Key declarations: main. | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/bdone_drafts_test.cpp#L11-L21) |
| [`engine/src/program/conv_cache_test.cpp`](../../../../OSS/Strata/engine/src/program/conv_cache_test.cpp#L29-L39) | Test/probe/fixture for conv cache. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/program/conv_cache_test.cpp - the conversation cache's retention policy: the shared root survives,. Key declarations: check, reuse_after_edit, main. Additional declarations: [`reuse_after_edit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/conv_cache_test.cpp#L37-L40); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/conv_cache_test.cpp#L57-L60). | [`L29–L39`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/conv_cache_test.cpp#L29-L39) |
| [`engine/src/program/draft_kv_plan_test.cpp`](../../../../OSS/Strata/engine/src/program/draft_kv_plan_test.cpp#L17-L27) | Test/probe/fixture for draft kv plan. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/program/draft_kv_plan_test.cpp - which path computes the draft layer's prompt K/V (header-only, CPU). Key declarations: check, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/draft_kv_plan_test.cpp#L23-L26). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/draft_kv_plan_test.cpp#L17-L27) |
| [`engine/src/program/generate.cpp`](../../../../OSS/Strata/engine/src/program/generate.cpp#L244-L254) | Native implementation for generate. The linked type or function is the nearest map into the file; follow its callers and paired tests. Key declarations: df2_tap_dump, under_wddm, spill_discrete_gpu. Additional declarations: [`under_wddm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/generate.cpp#L313-L316); [`spill_discrete_gpu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/generate.cpp#L327-L330); [`vram_free_note`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/generate.cpp#L341-L344). | [`L244–L254`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/generate.cpp#L244-L254) |
| [`engine/src/program/message_boundary_test.cpp`](../../../../OSS/Strata/engine/src/program/message_boundary_test.cpp#L5-L15) | Test/probe/fixture for message boundary. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Key declarations: main. | [`L5–L15`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/message_boundary_test.cpp#L5-L15) |
| [`engine/src/program/reply_branch_test.cpp`](../../../../OSS/Strata/engine/src/program/reply_branch_test.cpp#L17-L27) | Test/probe/fixture for reply branch. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: (asserts stay on in a Release build: the test is its own check). Key declarations: cat, to32, main. Additional declarations: [`to32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/reply_branch_test.cpp#L22-L25); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/reply_branch_test.cpp#L25-L28). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/reply_branch_test.cpp#L17-L27) |
| [`engine/src/program/split_ring_test.cpp`](../../../../OSS/Strata/engine/src/program/split_ring_test.cpp#L20-L30) | Test/probe/fixture for split ring. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Key declarations: make_offsets, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/split_ring_test.cpp#L26-L29). | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/program/split_ring_test.cpp#L20-L30) |

## Study exercise

Make a call graph from CLI argument parsing to one decode iteration; annotate where batching or prefill diverges from single-token decode.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
