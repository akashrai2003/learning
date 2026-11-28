# KV quantization, streaming, and window kernels

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

KV quantization, streaming, and window kernels

These kernel/parity files cover KV row formats, quantization/dequantization, streaming, hybrid cache behavior, and window management. They complement the higher-level KV placement rules: one decides residency and lifetime, the other operates on the row representation and movement.

**File mix:** .cpp: 6. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/kernels/kv_hybrid_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/kv_hybrid_parity.cpp#L32-L42) | Test/probe/fixture for kv hybrid. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/kv_hybrid_parity.cpp - hybrid K8V4 KV against host references (GPU, no model). Key declarations: ck, dalloc, fwht256_host_reference. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_hybrid_parity.cpp#L35-L38); [`fwht256_host_reference`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_hybrid_parity.cpp#L43-L46); [`quantize_block_q4_0_host`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_hybrid_parity.cpp#L58-L61). | [`L32–L42`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_hybrid_parity.cpp#L32-L42) |
| [`engine/src/kernels/kv_q4_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/kv_q4_parity.cpp#L29-L39) | Test/probe/fixture for kv q4. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/kv_q4_parity.cpp - Parity test for Q4_0 KV cache with orthonormal Walsh-Hadamard rotation. Key declarations: ck, dalloc, fwht256_host_reference. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q4_parity.cpp#L37-L40); [`fwht256_host_reference`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q4_parity.cpp#L46-L49); [`quantize_block_q4_0_host`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q4_parity.cpp#L65-L68). | [`L29–L39`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q4_parity.cpp#L29-L39) |
| [`engine/src/kernels/kv_q8_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/kv_q8_parity.cpp#L26-L36) | Test/probe/fixture for kv q8. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/kv_q8_parity.cpp - plan v0.3 P7: INT8 KV append/gather against a host reference (GPU, no model). Key declarations: ck, dalloc, bench. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q8_parity.cpp#L29-L32); [`bench`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q8_parity.cpp#L34-L37); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q8_parity.cpp#L80-L83). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_q8_parity.cpp#L26-L36) |
| [`engine/src/kernels/kv_steps_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/kv_steps_parity.cpp#L24-L34) | Test/probe/fixture for kv steps. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/kv_steps_parity.cpp - the batched K/V append (#783 PR-d): kv_append_q8_steps / kv_append_q4_steps for. Key declarations: ck, dalloc, fetch. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_steps_parity.cpp#L31-L34); [`fetch`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_steps_parity.cpp#L38-L41); [`zero`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_steps_parity.cpp#L44-L47). | [`L24–L34`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_steps_parity.cpp#L24-L34) |
| [`engine/src/kernels/kv_stream_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/kv_stream_parity.cpp#L33-L43) | Test/probe/fixture for kv stream. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/kv_stream_parity.cpp - KV streaming (kv_stream.hpp) against a fully resident pool (GPU, no model). Key declarations: ck, dalloc, halloc. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_stream_parity.cpp#L36-L39); [`halloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_stream_parity.cpp#L42-L45); [`Pools`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_stream_parity.cpp#L51-L54). | [`L33–L43`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_stream_parity.cpp#L33-L43) |
| [`engine/src/kernels/kv_window_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/kv_window_parity.cpp#L34-L44) | Test/probe/fixture for kv window. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/kv_window_parity.cpp - the verify window's KV calls on a STREAMED layer, as the engine makes them (GPU, no model). Key declarations: ck, dalloc, HostBuf. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_window_parity.cpp#L37-L40); [`HostBuf`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_window_parity.cpp#L43-L46); [`halloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_window_parity.cpp#L47-L50). | [`L34–L44`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/kv_window_parity.cpp#L34-L44) |

## Study exercise

Trace a KV row from storage format to read/attention use and inspect how a windowed or streamed row differs.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
