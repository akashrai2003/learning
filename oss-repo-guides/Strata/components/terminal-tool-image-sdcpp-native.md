# Terminal tool image sdcpp native

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 3 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **terminal tool image sdcpp native**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .py: 1, .cu: 1, .hpp: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`terminal/tools/image/sdcpp_native/apply.py`](../../../../OSS/Strata/terminal/tools/image/sdcpp_native/apply.py#L54-L64) | Python module/tool for apply. Follow the module entry or named function at the linked line, then its caller and tests. Opening note: tools/image/sdcpp_native/apply.py - put Strata's native Qwen-Image-2.1 DiT runner into a stable-diffusion.cpp checkout at the pinned commit (tools/image/qimage.py SD_CPP_COMMIT). Key declarations: edit, apply. Additional declarations: [`apply`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/apply.py#L63-L66). | [`L54–L64`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/apply.py#L54-L64) |
| [`terminal/tools/image/sdcpp_native/qi21-native.cu`](../../../../OSS/Strata/terminal/tools/image/sdcpp_native/qi21-native.cu#L22-L32) | GPU implementation or platform kernel for qi21 native. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: qi21-native.cu - Strata's native kernels for the Qwen-Image-2.1 DiT inside stable-diffusion.cpp (CUDA and HIP). Key declarations: qi_block_sum, k_tanh, k_swiglu. Additional declarations: [`k_tanh`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qi21-native.cu#L80-L83); [`k_swiglu`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qi21-native.cu#L191-L194); [`qi_ld16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qi21-native.cu#L258-L261). | [`L22–L32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qi21-native.cu#L22-L32) |
| [`terminal/tools/image/sdcpp_native/qwen_image_2_1_native.hpp`](../../../../OSS/Strata/terminal/tools/image/sdcpp_native/qwen_image_2_1_native.hpp#L49-L59) | Native interface and contract for qwen image 2 1 native. Start at the linked type or function and follow its implementations and callers. Opening note: qwen_image_2_1_native.hpp - Strata's native Qwen-Image-2.1 DiT runner for stable-diffusion.cpp (CUDA / HIP builds). Key declarations: QwenImage21NativeRunner, QwenImage21Runner, release. Additional declarations: [`QwenImage21Runner`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qwen_image_2_1_native.hpp#L83-L86); [`release`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qwen_image_2_1_native.hpp#L96-L99); [`fail`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qwen_image_2_1_native.hpp#L108-L111). | [`L49–L59`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/terminal/tools/image/sdcpp_native/qwen_image_2_1_native.hpp#L49-L59) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
