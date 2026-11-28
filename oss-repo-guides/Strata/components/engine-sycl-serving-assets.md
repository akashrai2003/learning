# Engine sycl serving assets

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 5 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine sycl serving assets**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 2, .sh: 1, .css: 1, .js: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Server lifecycle, monitoring, and recovery](./terminal-server-monitoring-and-lifecycle.md)
- [Python API server and engine process boundary](./terminal-http-server-and-engine-boundary.md)
- [Terminal control support and telemetry](./terminal-control-support-and-telemetry.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/sycl/serve/server_intel.py`](../../../../OSS/Strata/engine/sycl/serve/server_intel.py#L38-L48) | Python module/tool for server intel. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve/server.py for an Intel Arc: the same server, with the Intel pieces added from outside. Key declarations: install_xe_reader, gpu_reader, install_shared_embeddings. Additional declarations: [`gpu_reader`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/server_intel.py#L44-L47); [`install_shared_embeddings`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/server_intel.py#L51-L54); [`path`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/server_intel.py#L59-L62). | [`L38–L48`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/server_intel.py#L38-L48) |
| [`engine/sycl/serve/strata-sycl.sh`](../../../../OSS/Strata/engine/sycl/serve/strata-sycl.sh#L2-L12) | Supporting file for strata sycl. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/strata-sycl.sh#L2-L12) |
| [`engine/sycl/serve/web/switcher.css`](../../../../OSS/Strata/engine/sycl/serve/web/switcher.css#L1-L7) | UI/Node module for switcher. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: the model menu (sycl/serve/server_intel.py: a host that swaps models, config model_switcher). | [`L1–L7`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/web/switcher.css#L1-L7) |
| [`engine/sycl/serve/web/switcher.js`](../../../../OSS/Strata/engine/sycl/serve/web/switcher.js#L15-L25) | UI/Node module for switcher. The exported component/handler is the entry; follow its call sites to learn the state and API contract. Opening note: The model menu (sycl/serve/server_intel.py): a host that swaps models on one GPU (config model_switcher) offers. Key declarations: load, wait. Additional declarations: [`wait`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/web/switcher.js#L45-L48). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/web/switcher.js#L15-L25) |
| [`engine/sycl/serve/xe_telemetry.py`](../../../../OSS/Strata/engine/sycl/serve/xe_telemetry.py#L1-L11) | Python module/tool for xe telemetry. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Intel Arc readings for the server's Monitor tab: the shared reader in serve/telemetry.py. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/sycl/serve/xe_telemetry.py#L1-L11) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
