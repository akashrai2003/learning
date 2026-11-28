# Terminal test split

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal test split**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 5. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)
- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/tests/split/convert_check.py`](../../../../OSS/Strata/terminal/tests/split/convert_check.py#L18-L28) | Test/probe/fixture for convert check. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Check the loader's tensor conversion (src/split/src/tensor_convert.hpp) against gguf-py. Key declarations: main. | [`L18–L28`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/convert_check.py#L18-L28) |
| [`terminal/tests/split/test_split_engine.py`](../../../../OSS/Strata/terminal/tests/split/test_split_engine.py#L17-L27) | Test/probe/fixture for split engine. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: strata_control/split_engine.py (when the all-cards split engine may run) and src/split (no peer access in any path). Key declarations: cards, udq4, decide. Additional declarations: [`udq4`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_engine.py#L22-L25); [`decide`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_engine.py#L30-L33); [`Rule`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_engine.py#L36-L39). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_engine.py#L17-L27) |
| [`terminal/tests/split/test_split_gen_keys.py`](../../../../OSS/Strata/terminal/tests/split/test_split_gen_keys.py#L28-L38) | Test/probe/fixture for split gen keys. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The GEN keys serve/server.py can send an engine, against the keys the all-cards split engine's parser (src/split/tools/sfnx.cpp, parse_gen) accepts. Key declarations: server_keys, parser_keys, SplitGenKeys. Additional declarations: [`parser_keys`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_gen_keys.py#L44-L47); [`SplitGenKeys`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_gen_keys.py#L50-L53); [`test_every_key_the_server_can_send_is_classified`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_gen_keys.py#L51-L54). | [`L28–L38`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_gen_keys.py#L28-L38) |
| [`terminal/tests/split/test_split_hcsplit.py`](../../../../OSS/Strata/terminal/tests/split/test_split_hcsplit.py#L21-L31) | Test/probe/fixture for split hcsplit. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The NVIDIA split's prompt-path defaults (src/split), as pictures of the sources (no GPU). Key declarations: text, HcSplit, test_default_is_on_and_needs_the_calibrated_algorithm. Additional declarations: [`HcSplit`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_hcsplit.py#L25-L28); [`test_default_is_on_and_needs_the_calibrated_algorithm`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_hcsplit.py#L26-L29); [`test_nvidia_only`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_hcsplit.py#L36-L39). | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/test_split_hcsplit.py#L21-L31) |
| [`terminal/tests/split/tile_check.py`](../../../../OSS/Strata/terminal/tests/split/tile_check.py#L20-L30) | Test/probe/fixture for tile check. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: Check the prompt kernel's weight tiles against gguf-py. Key declarations: main, key. Additional declarations: [`key`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/tile_check.py#L60-L63). | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/split/tile_check.py#L20-L30) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
