# GGUF and Strata model artifact boundary

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 4 assigned tracked paths.

## Responsibility and call path

GGUF and Strata model artifact boundary

The artifact reader validates GGUF metadata and Strata-specific layout, locates tensors/shards, decodes quantized blocks when needed, and supplies model-family geometry to runtime loading. It is a boundary: setup/pack tools produce artifacts; the engine reader must reject invalid or unsupported layouts before runtime assumes offsets.

**File mix:** .cpp: 4. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Terminal tool model artifacts and quantization](./terminal-tool-model-artifacts-and-quantization.md)
- [Runtime quantization dispatch and CPU ISA tiers](./engine-quantization-runtime.md)
- [Qwen3.6 family engine](./engine-qwen36-family.md)
- [Engine test model format and quantization](./engine-test-model-format-and-quantization.md)
- [Engine artifact interfaces](./engine-artifact-interfaces.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/src/artifact/dequant.cpp`](../../../../OSS/Strata/engine/src/artifact/dequant.cpp#L6-L16) | Native implementation for dequant. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/artifact/dequant.cpp - the strata-dequant CLI (dequantize a GGUF tensor and dump F32). Key declarations: main. | [`L6–L16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/dequant.cpp#L6-L16) |
| [`engine/src/artifact/gguf_reader.cpp`](../../../../OSS/Strata/engine/src/artifact/gguf_reader.cpp#L7-L17) | Native implementation for gguf reader. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/artifact/gguf_reader.cpp - the strata-gguf CLI. Key declarations: main. | [`L7–L17`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader.cpp#L7-L17) |
| [`engine/src/artifact/gguf_reader_test.cpp`](../../../../OSS/Strata/engine/src/artifact/gguf_reader_test.cpp#L32-L42) | Test/probe/fixture for gguf reader. Read the assertion, then follow its production implementation; a test name describes intent, not full coverage. Opening note: src/artifact/gguf_reader_test.cpp - the reader refuses what it cannot arbitrate (synthetic GGUF, no model,. Key declarations: check, put, put_str. Additional declarations: [`put`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader_test.cpp#L37-L40); [`put_str`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader_test.cpp#L42-L45); [`write_gguf`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader_test.cpp#L49-L52). | [`L32–L42`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/gguf_reader_test.cpp#L32-L42) |
| [`engine/src/artifact/strata_reader.cpp`](../../../../OSS/Strata/engine/src/artifact/strata_reader.cpp#L13-L23) | Native implementation for strata reader. The linked type or function is the nearest map into the file; follow its callers and paired tests. Opening note: src/artifact/strata_reader.cpp - Native .strata v1.0 container reader (docs/FORMAT-SPEC.md §2). Key declarations: seek_abs, StrataFileReader::close, StrataFileReader::manifest_top_string. Additional declarations: [`StrataFileReader::close`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/strata_reader.cpp#L23-L26); [`StrataFileReader::manifest_top_string`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/strata_reader.cpp#L34-L37); [`StrataFileReader::manifest_top_uint`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/strata_reader.cpp#L38-L41). | [`L13–L23`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/src/artifact/strata_reader.cpp#L13-L23) |

## Study exercise

Follow one tensor from GGUF metadata through layout resolution to the consumer that loads its bytes. Then name one malformed artifact a test should reject.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
