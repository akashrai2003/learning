# Tools release grid

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 11 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **tools release grid**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 5, .sh: 2, .json: 2, .ps1: 1, .cu: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Source installer, model catalog, and orchestration](./terminal-source-setup-and-model-catalog.md)
- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`tools/release_grid/build/build_metal_feed.sh`](../../../../OSS/Strata/tools/release_grid/build/build_metal_feed.sh#L2-L12) | Supporting file for build feed. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/build/build_metal_feed.sh#L2-L12) |
| [`tools/release_grid/build/metal_inner.sh`](../../../../OSS/Strata/tools/release_grid/build/metal_inner.sh#L2-L12) | Supporting file for inner. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/build/metal_inner.sh#L2-L12) |
| [`tools/release_grid/cell_runner.py`](../../../../OSS/Strata/tools/release_grid/cell_runner.py#L108-L118) | Python module/tool for cell runner. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: cell_runner.py: runs on a TEST BOX (never on the owner PC). Key declarations: now, stamp, say. Additional declarations: [`stamp`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/cell_runner.py#L112-L115); [`say`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/cell_runner.py#L116-L119); [`clip`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/cell_runner.py#L120-L123). | [`L108–L118`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/cell_runner.py#L108-L118) |
| [`tools/release_grid/cells.json`](../../../../OSS/Strata/tools/release_grid/cells.json#L1-L11) | Configuration/build metadata for cells. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/cells.json#L1-L11) |
| [`tools/release_grid/fetch_models.py`](../../../../OSS/Strata/tools/release_grid/fetch_models.py#L33-L43) | Python module/tool for fetch models. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: fetch_models.py: the grid's model files, pinned by size and SHA-256. Key declarations: make_pins, sha256_of, load_lock. Additional declarations: [`sha256_of`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/fetch_models.py#L81-L84); [`load_lock`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/fetch_models.py#L92-L95); [`download`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/fetch_models.py#L96-L99). | [`L33–L43`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/fetch_models.py#L33-L43) |
| [`tools/release_grid/grid.py`](../../../../OSS/Strata/tools/release_grid/grid.py#L42-L52) | Python module/tool for grid. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: grid.py: the release test grid, driven from the owner PC (it starts nothing heavy here; every run goes through jobq on a test box). Key declarations: unmsys, parse_release, merged_profile. Additional declarations: [`parse_release`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid.py#L48-L51); [`merged_profile`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid.py#L58-L61); [`model_spec`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid.py#L67-L70). | [`L42–L52`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid.py#L42-L52) |
| [`tools/release_grid/grid_lib.py`](../../../../OSS/Strata/tools/release_grid/grid_lib.py#L26-L36) | Python module/tool for grid lib. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Shared logic of the release test grid: the cell list, the pass / fail rules and the summary table. Key declarations: load_cells, check_cells, cell_id. Additional declarations: [`check_cells`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid_lib.py#L35-L38); [`cell_id`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid_lib.py#L60-L63); [`expand`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid_lib.py#L64-L67). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/grid_lib.py#L26-L36) |
| [`tools/release_grid/models.lock.json`](../../../../OSS/Strata/tools/release_grid/models.lock.json#L1-L11) | Configuration/build metadata for models. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/models.lock.json#L1-L11) |
| [`tools/release_grid/strix/strix_rc0_cell.ps1`](../../../../OSS/Strata/tools/release_grid/strix/strix_rc0_cell.ps1#L1-L11) | Supporting file for strix rc0 cell. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/strix/strix_rc0_cell.ps1#L1-L11) |
| [`tools/release_grid/usage/usage_suite.py`](../../../../OSS/Strata/tools/release_grid/usage/usage_suite.py#L46-L56) | Python module/tool for usage suite. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: usage_suite.py: what people really do with a Strata server, as a standalone runner against any OpenAI-compatible endpoint. Key declarations: Client, __init__, _headers. Additional declarations: [`__init__`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/usage/usage_suite.py#L47-L50); [`_headers`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/usage/usage_suite.py#L53-L56); [`get`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/usage/usage_suite.py#L59-L62). | [`L46–L56`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/usage/usage_suite.py#L46-L56) |
| [`tools/release_grid/vram_hog.cu`](../../../../OSS/Strata/tools/release_grid/vram_hog.cu#L9-L19) | GPU implementation or platform kernel for vram hog. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: vram_hog.cu: holds N MiB of one GPU's memory for S seconds, so a big card behaves like a smaller one (the grid's VRAM-class cells). Key declarations: main. | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/release_grid/vram_hog.cu#L9-L19) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
