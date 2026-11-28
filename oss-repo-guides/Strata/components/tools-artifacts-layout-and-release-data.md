# Tools artifacts layout and release data

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **tools artifacts layout and release data**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`tools/release_manifest.py`](../../../../OSS/Strata/tools/release_manifest.py#L59-L69) | Python module/tool for release manifest. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The release the current docs describe, kept in one place: docs/data/release.json python tools/release_manifest.py --check fail when a current page or a version source disagrees pyt. Key declarations: load, read, first. Additional declarations: [`read`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_manifest.py#L64-L67); [`first`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_manifest.py#L69-L72); [`code_versions`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_manifest.py#L74-L77). | [`L59–L69`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_manifest.py#L59-L69) |
| [`tools/settings_register.py`](../../../../OSS/Strata/tools/settings_register.py#L63-L73) | Python module/tool for settings register. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: The settings register: every STRATA_* environment setting the engine reads, in one file (terminal/data/settings-register.json). Key declarations: _files, _rel, _read_lines. Additional declarations: [`_rel`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/settings_register.py#L77-L80); [`_read_lines`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/settings_register.py#L81-L84); [`_eval`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/settings_register.py#L93-L96). | [`L63–L73`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/settings_register.py#L63-L73) |
| [`tools/test_release_manifest.py`](../../../../OSS/Strata/tools/test_release_manifest.py#L11-L21) | Test/probe/fixture for release manifest. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The release manifest (docs/data/release.json) and the pages that quote it. Key declarations: ReleaseManifest, test_current_pages_agree_with_the_manifest, test_old_installer_names_are_found_and_rewritten. Additional declarations: [`test_current_pages_agree_with_the_manifest`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_release_manifest.py#L12-L15); [`test_old_installer_names_are_found_and_rewritten`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_release_manifest.py#L16-L19); [`test_version_lines_are_rewritten_and_a_second_pass_changes_nothing`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_release_manifest.py#L24-L27). | [`L11–L21`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_release_manifest.py#L11-L21) |
| [`tools/test_settings_register.py`](../../../../OSS/Strata/tools/test_settings_register.py#L23-L33) | Test/probe/fixture for settings register. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: The settings register must list exactly the STRATA_* settings the engine reads (tools/settings_register.py, terminal/data/settings-register.json). Key declarations: _register, SettingsRegister, setUpClass. Additional declarations: [`SettingsRegister`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_settings_register.py#L27-L30); [`setUpClass`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_settings_register.py#L29-L32); [`test_engine_reads_nothing_unregistered`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_settings_register.py#L34-L37). | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/test_settings_register.py#L23-L33) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
