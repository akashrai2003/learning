# App ui other screens

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **app ui other screens**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .tsx: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/host/src/screens/Serving.tsx`](../../../../OSS/Strata/app/host/src/screens/Serving.tsx#L14-L24) | UI/Node module for Serving. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: ServingScreen, generateKey, closeKey. Additional declarations: [`generateKey`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Serving.tsx#L36-L39); [`closeKey`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Serving.tsx#L37-L40); [`operation`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Serving.tsx#L64-L67). | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Serving.tsx#L14-L24) |
| [`app/host/src/screens/Skills.tsx`](../../../../OSS/Strata/app/host/src/screens/Skills.tsx#L10-L20) | UI/Node module for Skills. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: SkillsScreen, action, add. Additional declarations: [`action`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Skills.tsx#L21-L24); [`add`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Skills.tsx#L34-L37); [`openNew`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Skills.tsx#L49-L52). | [`L10–L20`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Skills.tsx#L10-L20) |
| [`app/host/src/screens/Tasks.tsx`](../../../../OSS/Strata/app/host/src/screens/Tasks.tsx#L15-L25) | UI/Node module for Tasks. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: TasksScreen, refresh, load. Additional declarations: [`refresh`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tasks.tsx#L24-L27); [`load`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tasks.tsx#L33-L36); [`action`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tasks.tsx#L47-L50). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tasks.tsx#L15-L25) |
| [`app/host/src/screens/Tuning.tsx`](../../../../OSS/Strata/app/host/src/screens/Tuning.tsx#L15-L25) | UI/Node module for Tuning. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Key declarations: Issue, TuningScreen, closeMore. Additional declarations: [`TuningScreen`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tuning.tsx#L20-L23); [`closeMore`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tuning.tsx#L47-L50); [`update`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tuning.tsx#L88-L91). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/host/src/screens/Tuning.tsx#L15-L25) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
