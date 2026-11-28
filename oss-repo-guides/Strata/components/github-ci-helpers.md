# Github ci helpers

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **github ci helpers**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 4, .sh: 3. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`.github/ci/inkling/b70_gate.sh`](../../../../OSS/Strata/.github/ci/inkling/b70_gate.sh#L2-L12) | Supporting file for b70 gate. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkling/b70_gate.sh#L2-L12) |
| [`.github/ci/inkling/c32_chat.py`](../../../../OSS/Strata/.github/ci/inkling/c32_chat.py#L21-L31) | Python module/tool for c32 chat. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: c32c_chat.py PORT [CLIENTS=32] [MAXTOK=24] [OFFSET=0] : like c32_chat.py, but client i asks about index i+OFFSET, so one client of a failed 32-client run can be repeated alone ("Wh. Key declarations: one. | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkling/c32_chat.py#L21-L31) |
| [`.github/ci/inkling/chat_check.py`](../../../../OSS/Strata/.github/ci/inkling/chat_check.py#L20-L30) | Python module/tool for chat check. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: chat0221.py PORT : three non-streaming chats on a local Strata server, the ANSWER TEXT is checked (not only the status code). Key declarations: chat. | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkling/chat_check.py#L20-L30) |
| [`.github/ci/inkling/longctx_chat.py`](../../../../OSS/Strata/.github/ci/inkling/longctx_chat.py#L1-L11) | Python module/tool for longctx chat. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: longctx_chat.py PORT TOKENS [NEEDLES] : a needle in a long prompt. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkling/longctx_chat.py#L1-L11) |
| [`.github/ci/inkling/serve_chat.py`](../../../../OSS/Strata/.github/ci/inkling/serve_chat.py#L97-L107) | Python module/tool for serve chat. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve_chat.py : start serve/server.py on a strata-inkling engine, run the three answer-text chats (chat_check.py), stop both. | [`L97–L107`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkling/serve_chat.py#L97-L107) |
| [`.github/ci/inkspeed/b70_mixsplit.sh`](../../../../OSS/Strata/.github/ci/inkspeed/b70_mixsplit.sh#L2-L12) | Supporting file for b70 mixsplit. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkspeed/b70_mixsplit.sh#L2-L12) |
| [`.github/ci/inkspeed/b70_speed.sh`](../../../../OSS/Strata/.github/ci/inkspeed/b70_speed.sh#L2-L12) | Supporting file for b70 speed. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/ci/inkspeed/b70_speed.sh#L2-L12) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
