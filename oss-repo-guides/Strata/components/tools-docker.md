# Tools docker

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 15 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **tools docker**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .sh: 6, .yml: 3, [no extension]: 1, .src: 1, .dockerignore: 1, .example: 1, .md: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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
| [`tools/docker/Dockerfile`](../../../../OSS/Strata/tools/docker/Dockerfile#L1-L11) | Supporting file for Dockerfile. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/Dockerfile#L1-L11) |
| [`tools/docker/Dockerfile.src`](../../../../OSS/Strata/tools/docker/Dockerfile.src#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/Dockerfile.src#L1-L11) |
| [`tools/docker/Dockerfile.src.dockerignore`](../../../../OSS/Strata/tools/docker/Dockerfile.src.dockerignore#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/Dockerfile.src.dockerignore#L1-L11) |
| [`tools/docker/build.sh`](../../../../OSS/Strata/tools/docker/build.sh#L2-L12) | Supporting file for build. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/build.sh#L2-L12) |
| [`tools/docker/compose/.env.example`](../../../../OSS/Strata/tools/docker/compose/.env.example#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/compose/.env.example#L1-L11) |
| [`tools/docker/compose/MAC.md`](../../../../OSS/Strata/tools/docker/compose/MAC.md#L1-L9) | Documentation for MAC. Its headings organize the contract or experiment; compare claims to code and revision context. | [`L1–L9`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/compose/MAC.md#L1-L9) |
| [`tools/docker/compose/docker-compose.amd.yml`](../../../../OSS/Strata/tools/docker/compose/docker-compose.amd.yml#L1-L11) | Configuration/build metadata for docker compose amd. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/compose/docker-compose.amd.yml#L1-L11) |
| [`tools/docker/compose/docker-compose.intel.yml`](../../../../OSS/Strata/tools/docker/compose/docker-compose.intel.yml#L1-L11) | Configuration/build metadata for docker compose intel. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/compose/docker-compose.intel.yml#L1-L11) |
| [`tools/docker/compose/docker-compose.nvidia.yml`](../../../../OSS/Strata/tools/docker/compose/docker-compose.nvidia.yml#L1-L11) | Configuration/build metadata for docker compose nvidia. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/compose/docker-compose.nvidia.yml#L1-L11) |
| [`tools/docker/entrypoint.sh`](../../../../OSS/Strata/tools/docker/entrypoint.sh#L123-L133) | Supporting file for entrypoint. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. Key declarations: walk. | [`L123–L133`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/entrypoint.sh#L123-L133) |
| [`tools/docker/fetch-engines.py`](../../../../OSS/Strata/tools/docker/fetch-engines.py#L45-L55) | Python module/tool for fetch engines. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: Fetch the engine packages for the Docker images from a release, checked against the signed update feed. Key declarations: log, pick, pick_shape. Additional declarations: [`pick`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/fetch-engines.py#L49-L52); [`pick_shape`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/fetch-engines.py#L57-L60); [`fetch_one`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/fetch-engines.py#L75-L78). | [`L45–L55`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/fetch-engines.py#L45-L55) |
| [`tools/docker/healthcheck.sh`](../../../../OSS/Strata/tools/docker/healthcheck.sh#L2-L12) | Supporting file for healthcheck. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/healthcheck.sh#L2-L12) |
| [`tools/docker/publish.sh`](../../../../OSS/Strata/tools/docker/publish.sh#L2-L12) | Supporting file for publish. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/publish.sh#L2-L12) |
| [`tools/docker/smoke-test.sh`](../../../../OSS/Strata/tools/docker/smoke-test.sh#L2-L12) | Supporting file for smoke test. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L12`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/smoke-test.sh#L2-L12) |
| [`tools/docker/strata-wrapper.sh`](../../../../OSS/Strata/tools/docker/strata-wrapper.sh#L2-L10) | Supporting file for strata wrapper. Its extension and folder indicate its build/runtime role; check the cited owner before assuming it executes. | [`L2–L10`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/tools/docker/strata-wrapper.sh#L2-L10) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
