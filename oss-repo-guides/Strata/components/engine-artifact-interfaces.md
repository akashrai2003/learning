# Engine artifact interfaces

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 6 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **engine artifact interfaces**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .hpp: 6. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

## Connected code pages

These links combine direct include/import edges with hand-selected architecture and test neighbors. They are useful next stops, not an exhaustive dependency graph.

- [Device discovery and runtime policy](./engine-runtime-device-execution-policy.md)


| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`engine/include/strata/artifact/dequant.hpp`](../../../../OSS/Strata/engine/include/strata/artifact/dequant.hpp#L33-L43) | Native interface and contract for dequant. Start at the linked type or function and follow its implementations and callers. Key declarations: fp16_to_fp32, bf16_to_fp32, read_u16. Additional declarations: [`bf16_to_fp32`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/dequant.hpp#L57-L60); [`read_u16`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/dequant.hpp#L64-L67); [`dequantize_q2_0`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/dequant.hpp#L69-L72). | [`L33–L43`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/dequant.hpp#L33-L43) |
| [`engine/include/strata/artifact/gguf_reader.hpp`](../../../../OSS/Strata/engine/include/strata/artifact/gguf_reader.hpp#L56-L66) | Native interface and contract for gguf reader. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/artifact/gguf_reader.hpp - generated from src/artifact/gguf_reader.cpp by. Key declarations: ggml_type_name, block_geometry, TensorInfo. Additional declarations: [`block_geometry`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/gguf_reader.hpp#L140-L143); [`TensorInfo`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/gguf_reader.hpp#L283-L286); [`elements`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/gguf_reader.hpp#L288-L291). | [`L56–L66`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/gguf_reader.hpp#L56-L66) |
| [`engine/include/strata/artifact/gguf_split.hpp`](../../../../OSS/Strata/engine/include/strata/artifact/gguf_split.hpp#L23-L33) | Native interface and contract for gguf split. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/artifact/gguf_split.hpp - the shards of a split model. Key declarations: gguf_split_paths. | [`L23–L33`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/gguf_split.hpp#L23-L33) |
| [`engine/include/strata/artifact/model_family.hpp`](../../../../OSS/Strata/engine/include/strata/artifact/model_family.hpp#L15-L25) | Native interface and contract for model family. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/artifact/model_family.hpp - which model family a GGUF holds, from its general.architecture. Key declarations: class, model_family_from_arch, model_family_arch. Additional declarations: [`model_family_from_arch`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/model_family.hpp#L23-L26); [`model_family_arch`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/model_family.hpp#L32-L35); [`model_family_title`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/model_family.hpp#L48-L51). | [`L15–L25`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/model_family.hpp#L15-L25) |
| [`engine/include/strata/artifact/strata_layout.hpp`](../../../../OSS/Strata/engine/include/strata/artifact/strata_layout.hpp#L35-L45) | Native interface and contract for strata layout. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/artifact/strata_layout.hpp - the two header layouts of a .strata v1.x file, and the one place that tells them apart. Key declarations: Probe, strict, probe_table. Additional declarations: [`strict`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_layout.hpp#L42-L45); [`probe_table`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_layout.hpp#L45-L48); [`strata_parse_header_frame`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_layout.hpp#L87-L90). | [`L35–L45`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_layout.hpp#L35-L45) |
| [`engine/include/strata/artifact/strata_reader.hpp`](../../../../OSS/Strata/engine/include/strata/artifact/strata_reader.hpp#L19-L29) | Native interface and contract for strata reader. Start at the linked type or function and follow its implementations and callers. Opening note: include/strata/artifact/strata_reader.hpp - Native .strata v1.0 container reader (docs/FORMAT-SPEC.md §2). Key declarations: class, StrataSectionEntry, StrataExpertEntry. Additional declarations: [`StrataSectionEntry`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_reader.hpp#L32-L35); [`StrataExpertEntry`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_reader.hpp#L42-L45); [`StrataHeader`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_reader.hpp#L56-L59). | [`L19–L29`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/engine/include/strata/artifact/strata_reader.hpp#L19-L29) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
