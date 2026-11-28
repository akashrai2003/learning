# Source installer, model catalog, and orchestration

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 1 assigned tracked paths.

## Responsibility and call path

Source installer, model catalog, and orchestration

`setup.py` is the source-checkout installer, not the released `strata launch` path. It detects hardware, selects a family/quant/context plan, installs dependencies/engine artifacts, obtains and verifies model files, prepares the model, and writes a run configuration. Its large size reflects the full installer workflow; follow its numbered phases and helper modules instead of reading it as one undifferentiated script.

**File mix:** .py: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Control hardware discovery and resource-fit planning](./terminal-control-hardware-and-resource-planning.md)
- [Control package installation, updates, and child-process lifecycle](./terminal-control-components-and-process-lifecycle.md)
- [Python API server and engine process boundary](./terminal-http-server-and-engine-boundary.md)
- [Test terminal install model and hardware](./test-terminal-install-model-and-hardware.md)
- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/setup.py`](../../../../OSS/Strata/terminal/setup.py#L85-L95) | Python module/tool for setup. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Strata one-click setup and start (Windows and Linux, NVIDIA or AMD GPUs). Key declarations: engine_src, strata_folder, home. Additional declarations: [`strata_folder`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/setup.py#L94-L97); [`home`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/setup.py#L106-L109); [`hf_endpoint`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/setup.py#L130-L133). | [`L85–L95`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/setup.py#L85-L95) |

## Study exercise

Follow a `--check` or dry planning path into one real setup step; mark network, filesystem, subprocess, and control-install branches.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
