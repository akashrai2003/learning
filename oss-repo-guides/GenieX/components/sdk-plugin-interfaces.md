# Sdk Plugin Interfaces

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 3

## Responsibility and boundaries

C++ plugin/model interfaces define runtime capabilities and optional operations. Follow virtual dispatch, default unsupported behavior, and exported C symbols.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/include/plugin/ILlm.h:L8-L28`](../../../../OSS/GenieX/sdk/include/plugin/ILlm.h#L8-L28) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/include/plugin/ILlm.h:L8-L28`](../../../../OSS/GenieX/sdk/include/plugin/ILlm.h#L8-L28) | Declarations: class ILlm { (L10) |
| [`sdk/include/plugin/IVlm.h:L8-L28`](../../../../OSS/GenieX/sdk/include/plugin/IVlm.h#L8-L28) | Declarations: class IVlm { (L10) |
| [`sdk/include/plugin/Plugin.h:L11-L31`](../../../../OSS/GenieX/sdk/include/plugin/Plugin.h#L11-L31) | Declarations: class Plugin { (L13) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
