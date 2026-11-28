# Terminal test sycl

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal test sycl**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
- [Launch command planning and process runner](./terminal-launch-command-and-runner.md)
- [Launch model library and persistent selection state](./terminal-launch-model-library-and-state.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/tests/sycl/test_info_line_experts.py`](../../../../OSS/Strata/terminal/tests/sycl/test_info_line_experts.py#L16-L26) | Test/probe/fixture for info line experts. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: #5012 (SYCL): the Intel engine's INFO line names experts= beside expert_slots=, so the Monitor shows "cached / all" experts. Key declarations: info_call, InfoLineExperts, test_experts_sits_beside_expert_slots. Additional declarations: [`InfoLineExperts`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_info_line_experts.py#L39-L42); [`test_experts_sits_beside_expert_slots`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_info_line_experts.py#L40-L43); [`test_experts_is_layers_times_experts`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_info_line_experts.py#L44-L47). | [`L16–L26`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_info_line_experts.py#L16-L26) |
| [`terminal/tests/sycl/test_intel_two_card_spec.py`](../../../../OSS/Strata/terminal/tests/sycl/test_intel_two_card_spec.py#L26-L36) | Test/probe/fixture for intel two card spec. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: strata_control/intel_spec.py: --spec 2 for a run config on exactly two Arc B-series (Battlemage) cards. Key declarations: spec_of, test_battlemage_by_pci_id, test_two_b_series_cards_get_spec_2. Additional declarations: [`test_battlemage_by_pci_id`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_intel_two_card_spec.py#L30-L33); [`test_two_b_series_cards_get_spec_2`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_intel_two_card_spec.py#L41-L44); [`test_everything_else_stays`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_intel_two_card_spec.py#L51-L54). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_intel_two_card_spec.py#L26-L36) |
| [`terminal/tests/sycl/test_setup_intel_prefill.py`](../../../../OSS/Strata/terminal/tests/sycl/test_setup_intel_prefill.py#L20-L30) | Test/probe/fixture for setup intel prefill. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: sycl/setup_intel.py: the prompt chunk size setup recommends for an Intel card (--prefill). Key declarations: prefill_of, test_helper_values, test_config_battlemage_long_context. Additional declarations: [`test_helper_values`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_setup_intel_prefill.py#L26-L29); [`test_config_battlemage_long_context`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_setup_intel_prefill.py#L36-L39); [`test_config_battlemage_32k_keeps_4096`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_setup_intel_prefill.py#L40-L43). | [`L20–L30`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_setup_intel_prefill.py#L20-L30) |
| [`terminal/tests/sycl/test_strata_sycl_env.py`](../../../../OSS/Strata/terminal/tests/sycl/test_strata_sycl_env.py#L26-L36) | Test/probe/fixture for strata sycl env. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: #4546 / #4639: sycl/serve/strata-sycl.sh passes the STRATA_* settings of its environment into the container, a value of 0 included. Key declarations: LauncherPassesZero, run_launcher, passed. Additional declarations: [`run_launcher`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_strata_sycl_env.py#L27-L30); [`passed`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_strata_sycl_env.py#L44-L47); [`test_a_setting_of_zero_reaches_the_container`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_strata_sycl_env.py#L47-L50). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tests/sycl/test_strata_sycl_env.py#L26-L36) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
