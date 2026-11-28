# Engine qwen35 interfaces

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine qwen35 interfaces**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .hpp: 5. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
| [`engine/include/strata/qwen35/context_fit.hpp`](../../../../OSS/Strata/engine/include/strata/qwen35/context_fit.hpp#L22-L32) | Native interface and contract for context fit. Start at the linked type or function and follow its implementations and callers. Opening note: strata-q36 (Qwen3.6-35B-A3B): does one session's context fit the card, checked before its K / V are allocated (GitHub #5715). Key declarations: OneSessionInput, OneSessionFit, one_session_staging_counted. Additional declarations: [`OneSessionFit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/context_fit.hpp#L36-L39); [`one_session_staging_counted`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/context_fit.hpp#L46-L49); [`one_session_fit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/context_fit.hpp#L50-L53). | [`L22–L32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/context_fit.hpp#L22-L32) |
| [`engine/include/strata/qwen35/engine.hpp`](../../../../OSS/Strata/engine/include/strata/qwen35/engine.hpp#L1-L11) | Native interface and contract for engine. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/qwen35/engine.hpp - the Qwen3.6-35B-A3B (GGUF architecture qwen35moe) engine path as a library:. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/engine.hpp#L1-L11) |
| [`engine/include/strata/qwen35/expert_info.hpp`](../../../../OSS/Strata/engine/include/strata/qwen35/expert_info.hpp#L13-L23) | Native interface and contract for expert info. Start at the linked type or function and follow its implementations and callers. Key declarations: ExpertInfo, expert_info, expert_info_line. Additional declarations: [`expert_info`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/expert_info.hpp#L22-L25); [`expert_info_line`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/expert_info.hpp#L35-L38). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/expert_info.hpp#L13-L23) |
| [`engine/include/strata/qwen35/hybrid_fit.hpp`](../../../../OSS/Strata/engine/include/strata/qwen35/hybrid_fit.hpp#L20-L30) | Native interface and contract for hybrid fit. Start at the linked type or function and follow its implementations and callers. Opening note: strata-q36 (Qwen3.6-35B-A3B): the hybrid expert placement's slot count and its VRAM need, with the fallback of GitHub #5533 / #5285. Key declarations: HybridIn, HybridPlan, hybrid_plan_with. Additional declarations: [`HybridPlan`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/hybrid_fit.hpp#L38-L41); [`hybrid_plan_with`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/hybrid_fit.hpp#L46-L49); [`hybrid_plan`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/hybrid_fit.hpp#L67-L70). | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/hybrid_fit.hpp#L20-L30) |
| [`engine/include/strata/qwen35/sampling.hpp`](../../../../OSS/Strata/engine/include/strata/qwen35/sampling.hpp#L13-L23) | Native interface and contract for sampling. Start at the linked type or function and follow its implementations and callers. Key declarations: Sampling, needs_logits, apply_penalties. Additional declarations: [`needs_logits`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/sampling.hpp#L17-L20); [`apply_penalties`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/sampling.hpp#L24-L27); [`penalty_history_start`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/sampling.hpp#L42-L45). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/qwen35/sampling.hpp#L13-L23) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
