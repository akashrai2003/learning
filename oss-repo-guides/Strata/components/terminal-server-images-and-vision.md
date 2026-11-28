# Server image input and vision preprocessing

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 1 assigned tracked paths.

## Responsibility and call path

Server image input and vision preprocessing

Image requests are normalized and constrained before the model-specific vision process receives embeddings. Image decoding, file/URL policy, orientation, token budget, and engine process invocation form separate stages. Read all of them before assuming an image block reaches the engine unchanged.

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

- [Control package installation, updates, and child-process lifecycle](./terminal-control-components-and-process-lifecycle.md)
- [Terminal server request and runtime support](./terminal-server-request-and-runtime-support.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/serve/images.py`](../../../../OSS/Strata/terminal/serve/images.py#L75-L85) | Python module/tool for images. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: serve/images.py - image generation (Qwen-Image-2.1-Turbo) through stable-diffusion.cpp's sd-cli. Key declarations: ImageRequestError, ImageJobFailed, parse_size. Additional declarations: [`ImageJobFailed`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/images.py#L79-L82); [`parse_size`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/images.py#L83-L86); [`_int_field`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/images.py#L100-L103). | [`L75–L85`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/serve/images.py#L75-L85) |

## Study exercise

Trace a base64 image request through validation, decode/resize/format handling, vision encoder, and resulting prompt representation.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
