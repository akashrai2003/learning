# Terminal tool image generation

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 2 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal tool image generation**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 2. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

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


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/tools/image/install.py`](../../../../OSS/Strata/terminal/tools/image/install.py#L26-L36) | Python module/tool for install. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: tools/image/install.py - image generation (Qwen-Image-2.1-Turbo) for an existing Strata install, or on its own: compiles sd-cli for the backend (setup.py's build_image_engine), dow. Key declarations: detect_gpu, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/install.py#L44-L47). | [`L26–L36`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/install.py#L26-L36) |
| [`terminal/tools/image/qimage.py`](../../../../OSS/Strata/terminal/tools/image/qimage.py#L65-L75) | Python module/tool for qimage. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: tools/image/qimage.py - Qwen-Image-2.1-Turbo for Strata's image endpoint: stable-diffusion.cpp (sd-cli) at a pinned commit, built for this PC's GPU, and the model's three files at. Key declarations: pick_quant, is_apu, pick_backend. Additional declarations: [`is_apu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/qimage.py#L80-L83); [`pick_backend`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/qimage.py#L88-L91); [`default_args`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/qimage.py#L100-L103). | [`L65–L75`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/qimage.py#L65-L75) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
