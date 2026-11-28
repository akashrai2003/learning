# Engine test multi gpu and split

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine test multi gpu and split**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 7. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine program interfaces](./engine-program-interfaces.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)
- [Engine tp interfaces](./engine-tp-interfaces.md)
- [Expert placement, pinning, and transfers](./engine-runtime-expert-residency-io.md)
- [Engine kernels cpu contracts](./engine-kernels-cpu-contracts.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/tests/core/split_lend_complement_test.cpp`](../../../../OSS/Strata/engine/tests/core/split_lend_complement_test.cpp#L62-L72) | Test/probe/fixture for split lend complement. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The resident RAM mode with a layer split: the compact copy holds the experts no stage's cache holds AND each. Key declarations: require, TempDirectory, truth_byte. Additional declarations: [`TempDirectory`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/core/split_lend_complement_test.cpp#L66-L69); [`truth_byte`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/core/split_lend_complement_test.cpp#L81-L84); [`Rig`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/core/split_lend_complement_test.cpp#L88-L91). | [`L62–L72`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/core/split_lend_complement_test.cpp#L62-L72) |
| [`engine/tests/cuda/vhead_bitplane_test.cpp`](../../../../OSS/Strata/engine/tests/cuda/vhead_bitplane_test.cpp#L25-L35) | Test/probe/fixture for vhead bitplane. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: tests/cuda/vhead_bitplane_test.cpp - Parity & latency test for exact 2-stage bit-plane LM head (Q8_0 & Q6_K). Key declarations: ck, test_type, main. Additional declarations: [`test_type`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/cuda/vhead_bitplane_test.cpp#L32-L35); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/cuda/vhead_bitplane_test.cpp#L238-L241). | [`L25–L35`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/cuda/vhead_bitplane_test.cpp#L25-L35) |
| [`engine/tests/program/split_part_price_test.cpp`](../../../../OSS/Strata/engine/tests/program/split_part_price_test.cpp#L23-L33) | Test/probe/fixture for split part price. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: #5722: a layer split prices each participant's prompt-path loan (Prefill::bytes_needed) on THAT participant's device. Key declarations: FakeOnDevice, Card, price_now. Additional declarations: [`Card`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_part_price_test.cpp#L33-L36); [`price_now`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_part_price_test.cpp#L36-L39); [`Part`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_part_price_test.cpp#L40-L43). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_part_price_test.cpp#L23-L33) |
| [`engine/tests/program/split_rules_test.cpp`](../../../../OSS/Strata/engine/tests/program/split_rules_test.cpp#L14-L24) | Test/probe/fixture for split rules. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The auto layer split's stage-size rule (#1616): no GPU, no model. Key declarations: main. | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_rules_test.cpp#L14-L24) |
| [`engine/tests/program/split_walk_test.cpp`](../../../../OSS/Strata/engine/tests/program/split_walk_test.cpp#L12-L22) | Test/probe/fixture for split walk. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: tests/program/split_walk_test.cpp - the layer split's spill walk (include/strata/program/split_walk.hpp): who is short, who is not, and what is given up in which order. Key declarations: check, iq3s, main. Additional declarations: [`iq3s`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_walk_test.cpp#L18-L21); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_walk_test.cpp#L30-L33). | [`L12–L22`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/program/split_walk_test.cpp#L12-L22) |
| [`engine/tests/tp/mpi_runtime_test.cpp`](../../../../OSS/Strata/engine/tests/tp/mpi_runtime_test.cpp#L1-L11) | Test/probe/fixture for mpi runtime. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/tp/mpi_runtime_test.cpp#L1-L11) |
| [`engine/tests/tp/nccl_runtime_test.cpp`](../../../../OSS/Strata/engine/tests/tp/nccl_runtime_test.cpp#L8-L18) | Test/probe/fixture for nccl runtime. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Key declarations: check, Device, Stream. Additional declarations: [`Device`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/tp/nccl_runtime_test.cpp#L11-L14); [`Stream`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/tp/nccl_runtime_test.cpp#L18-L21); [`Graph`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/tp/nccl_runtime_test.cpp#L23-L26). | [`L8–L18`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/tests/tp/nccl_runtime_test.cpp#L8-L18) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
