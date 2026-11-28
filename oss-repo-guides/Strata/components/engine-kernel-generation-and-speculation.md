# Engine kernel generation and speculation

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine kernel generation and speculation**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 5. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [KV state and speculative decode runtime](./engine-runtime-kv-and-speculation.md)
- [Device discovery and runtime policy](./engine-runtime-device-execution-policy.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/kernels/sampler_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/sampler_parity.cpp#L27-L37) | Test/probe/fixture for sampler. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/sampler_parity.cpp - P2.S2's test for the sampler chain. Key declarations: check, reference_pick, reference_cut. Additional declarations: [`reference_pick`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/sampler_parity.cpp#L36-L39); [`reference_cut`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/sampler_parity.cpp#L72-L75); [`PhiloxRound`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/sampler_parity.cpp#L137-L140). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/sampler_parity.cpp#L27-L37) |
| [`engine/src/kernels/spec_proposal_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/spec_proposal_parity.cpp#L28-L38) | Test/probe/fixture for spec proposal. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Explicit mu/NULL verifier against a CPU oracle; CUDA/HIP, no model or tracing. Key declarations: Result, Case, require. Additional declarations: [`Case`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_proposal_parity.cpp#L29-L32); [`require`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_proposal_parity.cpp#L34-L37); [`cu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_proposal_parity.cpp#L35-L38). | [`L28–L38`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_proposal_parity.cpp#L28-L38) |
| [`engine/src/kernels/spec_verify_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/spec_verify_parity.cpp#L30-L40) | Test/probe/fixture for spec verify. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/spec_verify_parity.cpp - the GPU verifier of probabilistic draft acceptance (sample_tokens_spec) against. Key declarations: check, host_philox_uniform, PList. Additional declarations: [`host_philox_uniform`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_verify_parity.cpp#L37-L40); [`PList`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_verify_parity.cpp#L52-L55); [`chain_list`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_verify_parity.cpp#L59-L62). | [`L30–L40`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/spec_verify_parity.cpp#L30-L40) |
| [`engine/src/kernels/verify_batch_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/verify_batch_parity.cpp#L38-L48) | Test/probe/fixture for verify batch. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/verify_batch_parity.cpp - the verify window's one-launch forms (the hyper-connection write, the PLE post-ops) against the per-token launches they. Key declarations: ck, dalloc, read. Additional declarations: [`dalloc`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_batch_parity.cpp#L49-L52); [`read`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_batch_parity.cpp#L58-L61); [`upload`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_batch_parity.cpp#L65-L68). | [`L38–L48`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_batch_parity.cpp#L38-L48) |
| [`engine/src/kernels/verify_parity.cpp`](../../../../OSS/Strata/engine/src/kernels/verify_parity.cpp#L26-L36) | Test/probe/fixture for verify. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/kernels/verify_parity.cpp - batched / split verify-window kernels against the kernels they replace, BITWISE. Key declarations: check, dev, up. Additional declarations: [`dev`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_parity.cpp#L33-L36); [`up`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_parity.cpp#L38-L41); [`down`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_parity.cpp#L41-L44). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/kernels/verify_parity.cpp#L26-L36) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
