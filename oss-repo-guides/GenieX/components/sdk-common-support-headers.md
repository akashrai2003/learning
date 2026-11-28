# Sdk Common Support Headers

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 5

## Responsibility and boundaries

Sdk Common Support Headers groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/include/image_utils.h:L28-L48`](../../../../OSS/GenieX/sdk/include/image_utils.h#L28-L48) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/include/image_utils.h:L28-L48`](../../../../OSS/GenieX/sdk/include/image_utils.h#L28-L48) | Declarations: oss << prefix << std::hex << std::setw(6) << std::setfill('0') << dist(rng) << ext; (L30); throw std::runtime_error("ffprobe failed to get image dimensions"); (L47); throw std::runtime_error("Failed to read image dimensions file"); (L53); throw std::runtime_error("Failed to parse image dimensions: " + result); (L66); return std::make_pair(width, height); (L72); throw std::runtime_error("ffmpeg resize failed: " + cmd); (L106); … 6 more |
| [`sdk/include/logging.h:L21-L41`](../../../../OSS/GenieX/sdk/include/logging.h#L21-L41) | Declarations: return fmt::format("nullptr"); (L23); return fmt::format("{}", arg); (L25); return fmt::format("{}", static_cast<const void*>(arg)); (L28); return fmt::format("{}", *arg); (L30); return fmt::format("{}", arg); (L33); struct fmt::formatter<geniex_LogLevel> { (L62); … 51 more |
| [`sdk/include/power_mode_alias.h:L1-L19`](../../../../OSS/GenieX/sdk/include/power_mode_alias.h#L1-L19) | .h file, 65 lines; inspect its callers and package contract. |
| [`sdk/include/profile.h:L1-L19`](../../../../OSS/GenieX/sdk/include/profile.h#L1-L19) | .h file, 25 lines; inspect its callers and package contract. |
| [`sdk/include/utils.h:L42-L62`](../../../../OSS/GenieX/sdk/include/utils.h#L42-L62) | Declarations: struct Utf8CallbackWrapper { (L44) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
