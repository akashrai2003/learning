# App ui design system

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 12 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **app ui design system**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .css: 12. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/host/src/styles/annotation-fixes.css`](../../../../OSS/Strata/app/host/src/styles/annotation-fixes.css#L1-L11) | UI/Node module for annotation fixes. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Review annotations, 9 October 2026. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/annotation-fixes.css#L1-L11) |
| [`app/host/src/styles/app.css`](../../../../OSS/Strata/app/host/src/styles/app.css#L742-L752) | UI/Node module for app. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: ============================================================================. Key declarations: and, the. Additional declarations: [`the`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/app.css#L881-L884). | [`L742–L752`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/app.css#L742-L752) |
| [`app/host/src/styles/board.css`](../../../../OSS/Strata/app/host/src/styles/board.css#L1-L11) | UI/Node module for board. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: The task board (Tasks > Board) and its sidebar count. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/board.css#L1-L11) |
| [`app/host/src/styles/engine-tab.css`](../../../../OSS/Strata/app/host/src/styles/engine-tab.css#L1-L11) | UI/Node module for engine tab. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Settings > Engine: the engines installed on this computer. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/engine-tab.css#L1-L11) |
| [`app/host/src/styles/gpu-roles.css`](../../../../OSS/Strata/app/host/src/styles/gpu-roles.css#L1-L11) | UI/Node module for gpu roles. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Main / Helper / Off for every graphics card (GpuRoles.tsx). | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/gpu-roles.css#L1-L11) |
| [`app/host/src/styles/kit/components.css`](../../../../OSS/Strata/app/host/src/styles/kit/components.css#L1-L11) | UI/Node module for components. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Strata UI — components. Requires tokens.css. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/kit/components.css#L1-L11) |
| [`app/host/src/styles/kit/tokens.css`](../../../../OSS/Strata/app/host/src/styles/kit/tokens.css#L1-L11) | UI/Node module for tokens. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Strata UI — tokens. Derived from the Gainsty design system. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/kit/tokens.css#L1-L11) |
| [`app/host/src/styles/liquid.css`](../../../../OSS/Strata/app/host/src/styles/liquid.css#L1-L11) | UI/Node module for liquid. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: ============================================================================. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/liquid.css#L1-L11) |
| [`app/host/src/styles/model-run.css`](../../../../OSS/Strata/app/host/src/styles/model-run.css#L1-L11) | UI/Node module for model run. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Model setup, run profiles and expert editing share the existing Strata kit. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/model-run.css#L1-L11) |
| [`app/host/src/styles/monitor.css`](../../../../OSS/Strata/app/host/src/styles/monitor.css#L1-L11) | UI/Node module for monitor. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Original Monitor composition and chart geometry in the current design system. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/monitor.css#L1-L11) |
| [`app/host/src/styles/onboarding.css`](../../../../OSS/Strata/app/host/src/styles/onboarding.css#L1-L11) | UI/Node module for onboarding. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: A small, visual funnel built from Strata's existing type, colour and icon system. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/onboarding.css#L1-L11) |
| [`app/host/src/styles/time-skip.css`](../../../../OSS/Strata/app/host/src/styles/time-skip.css#L1-L11) | UI/Node module for time skip. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: Result-first Time-skip. The 400px rail shows one readable artifact at a time. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/styles/time-skip.css#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
