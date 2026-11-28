# Terminal test time skip

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal test time skip**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 3, [no extension]: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/tests/time_skip/.gitignore`](../../../../OSS/Strata/terminal/tests/time_skip/.gitignore#L1-L2) | Test/probe/fixture for gitignore. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. | [`L1–L2`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/.gitignore#L1-L2) |
| [`terminal/tests/time_skip/test_apply_attempt.py`](../../../../OSS/Strata/terminal/tests/time_skip/test_apply_attempt.py#L17-L27) | Test/probe/fixture for apply attempt. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Applying a revision attempt the person chose after review (a run with no deciding checks keeps the baseline). Key declarations: TestApplyChosenAttempt, test_a_reviewed_attempt_can_be_applied_and_undone, revise. Additional declarations: [`test_a_reviewed_attempt_can_be_applied_and_undone`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_apply_attempt.py#L18-L21); [`revise`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_apply_attempt.py#L19-L22); [`test_a_missing_attempt_is_refused`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_apply_attempt.py#L32-L35). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_apply_attempt.py#L17-L27) |
| [`terminal/tests/time_skip/test_atomic.py`](../../../../OSS/Strata/terminal/tests/time_skip/test_atomic.py#L17-L27) | Test/probe/fixture for atomic. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: atomic.replace: a file another program is reading is waited for, not failed on (Windows "Access is denied"). Key declarations: TestReplace, setUp, test_plain_replace. Additional declarations: [`setUp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_atomic.py#L18-L21); [`test_plain_replace`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_atomic.py#L21-L24); [`test_a_held_file_is_waited_for_on_windows_and_the_error_is_kept_elsewhere`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_atomic.py#L27-L30). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_atomic.py#L17-L27) |
| [`terminal/tests/time_skip/test_time_skip.py`](../../../../OSS/Strata/terminal/tests/time_skip/test_time_skip.py#L27-L37) | Test/probe/fixture for time skip. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Time-skip contract tests. These are the scenarios the integration specification requires, and the ones that matter most are the *negative* ones: a regression must be rejected, an u. Key declarations: _py, _has, TimeSkipCase. Additional declarations: [`_has`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_time_skip.py#L37-L40); [`TimeSkipCase`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_time_skip.py#L41-L44); [`setUp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_time_skip.py#L42-L45). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/time_skip/test_time_skip.py#L27-L37) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
