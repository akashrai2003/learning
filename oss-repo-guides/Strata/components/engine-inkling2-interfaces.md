# Engine inkling2 interfaces

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine inkling2 interfaces**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .hpp: 2. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
| [`engine/include/strata/inkling2/inkling2_loop.hpp`](../../../../OSS/Strata/engine/include/strata/inkling2/inkling2_loop.hpp#L29-L39) | Native interface and contract for inkling2 loop. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/inkling2/inkling2_loop.hpp - Native ModelFamily::Inkling2Loop + DSpark Block-8 Markov primitives. Key declarations: physical_layer_for_visit, pass_for_visit. Additional declarations: [`pass_for_visit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/inkling2/inkling2_loop.hpp#L38-L41). | [`L29–L39`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/inkling2/inkling2_loop.hpp#L29-L39) |
| [`engine/include/strata/inkling2/profile_rules.hpp`](../../../../OSS/Strata/engine/include/strata/inkling2/profile_rules.hpp#L23-L33) | Native interface and contract for profile rules. Start at the linked type or function and follow its implementations and callers. Opening note: Ported from strata-inkling2 by kuraneko1 (_ryu15_). Key declarations: class, ArchProfile, select_arch_profile. Additional declarations: [`ArchProfile`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/inkling2/profile_rules.hpp#L29-L32); [`select_arch_profile`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/inkling2/profile_rules.hpp#L46-L49); [`vram_regime_name`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/inkling2/profile_rules.hpp#L103-L106). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/inkling2/profile_rules.hpp#L23-L33) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
