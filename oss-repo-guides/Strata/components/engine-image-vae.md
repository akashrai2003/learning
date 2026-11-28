# Engine image vae

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 7 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine image vae**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .cpp: 4, .hpp: 2, .cu: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Engine image interfaces](./engine-image-interfaces.md)
- [Engine kernel api contracts](./engine-kernel-api-contracts.md)
- [Engine hip compat interfaces](./engine-hip-compat-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/image/vae/convert.hpp`](../../../../OSS/Strata/engine/src/image/vae/convert.hpp#L21-L31) | Native interface and contract for convert. Start at the linked type or function and follow its implementations and callers. Opening note: src/image/vae/convert.hpp - host-side weight conversion of Strata's VAE decoder, split over threads. Key declarations: parallel_ranges, bf16_at, bf16_to_f32_range. Additional declarations: [`bf16_at`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/convert.hpp#L33-L36); [`bf16_to_f32_range`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/convert.hpp#L36-L39); [`bf16_conv_to_f16_rows`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/convert.hpp#L41-L44). | [`L21–L31`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/convert.hpp#L21-L31) |
| [`engine/src/image/vae/qi21_pixels.cpp`](../../../../OSS/Strata/engine/src/image/vae/qi21_pixels.cpp#L15-L25) | Native implementation for qi21 pixels. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/vae/qi21_pixels.cpp - see include/strata/image/qi21_pixels.hpp. Key declarations: qi21_float_to_u8, qi21_picture_to_u8. Additional declarations: [`qi21_picture_to_u8`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_pixels.cpp#L22-L25). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_pixels.cpp#L15-L25) |
| [`engine/src/image/vae/qi21_pixels_check_main.cpp`](../../../../OSS/Strata/engine/src/image/vae/qi21_pixels_check_main.cpp#L14-L24) | Native implementation for qi21 pixels check main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/vae/qi21_pixels_check_main.cpp - test program strata-pixels-check (not shipped): qi21_float_to_u8 on a. Key declarations: main. | [`L14–L24`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_pixels_check_main.cpp#L14-L24) |
| [`engine/src/image/vae/qi21_vae_io_check_main.cpp`](../../../../OSS/Strata/engine/src/image/vae/qi21_vae_io_check_main.cpp#L25-L35) | Native implementation for qi21 vae io check main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/vae/qi21_vae_io_check_main.cpp - test program strata-vae-io-check (not shipped): the two byte-comparable. Key declarations: read_f32, read_shape, fused_u8. Additional declarations: [`read_shape`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_vae_io_check_main.cpp#L34-L37); [`fused_u8`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_vae_io_check_main.cpp#L42-L45); [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_vae_io_check_main.cpp#L50-L53). | [`L25–L35`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/qi21_vae_io_check_main.cpp#L25-L35) |
| [`engine/src/image/vae/safetensors_lite.hpp`](../../../../OSS/Strata/engine/src/image/vae/safetensors_lite.hpp#L17-L27) | Native interface and contract for safetensors lite. Start at the linked type or function and follow its implementations and callers. Opening note: src/image/vae/safetensors_lite.hpp - read the tensor table of a .safetensors file (the format: an 8-byte little-endian. Key declarations: StTensor, StFile, Parser. Additional declarations: [`StFile`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/safetensors_lite.hpp#L23-L26); [`Parser`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/safetensors_lite.hpp#L29-L32); [`ws`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/safetensors_lite.hpp#L34-L37). | [`L17–L27`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/safetensors_lite.hpp#L17-L27) |
| [`engine/src/image/vae/wan_vae.cu`](../../../../OSS/Strata/engine/src/image/vae/wan_vae.cu#L50-L60) | GPU implementation or platform kernel for wan vae. Start from the linked declaration/kernel and establish dispatch shape and data layout before interpreting arithmetic. Opening note: src/image/vae/wan_vae.cu - Strata's Qwen-Image-2.1 VAE decoder (see include/strata/image/wan_vae.hpp). Key declarations: GatherMode, rms_inv_kernel, softmax_rows_kernel. Additional declarations: [`rms_inv_kernel`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/wan_vae.cu#L72-L75); [`softmax_rows_kernel`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/wan_vae.cu#L166-L169); [`Pool`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/wan_vae.cu#L198-L201). | [`L50–L60`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/wan_vae.cu#L50-L60) |
| [`engine/src/image/vae/wan_vae_decode_main.cpp`](../../../../OSS/Strata/engine/src/image/vae/wan_vae_decode_main.cpp#L27-L37) | Native implementation for wan vae decode main. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/image/vae/wan_vae_decode_main.cpp - test program for Strata's VAE decoder (OWN-5 gate harness). Key declarations: read_file, main. Additional declarations: [`main`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/wan_vae_decode_main.cpp#L36-L39). | [`L27–L37`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/image/vae/wan_vae_decode_main.cpp#L27-L37) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
