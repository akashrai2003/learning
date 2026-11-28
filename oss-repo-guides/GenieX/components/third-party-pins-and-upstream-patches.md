# Third Party Pins And Upstream Patches

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 8

## Responsibility and boundaries

Submodule pins and patch files record external integrations. Update a deliberate pin or patch; do not edit vendor code directly.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/patches/.gitattributes:L1-L1`](../../../../OSS/GenieX/sdk/patches/.gitattributes#L1-L1) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/patches/.gitattributes:L1-L1`](../../../../OSS/GenieX/sdk/patches/.gitattributes#L1-L1) | extensionless file, 1 lines; inspect its callers and package contract. |
| [`sdk/patches/llama-hexagon-power-mode-setter.patch:L1-L19`](../../../../OSS/GenieX/sdk/patches/llama-hexagon-power-mode-setter.patch#L1-L19) | .patch file, 43 lines; inspect its callers and package contract. |
| [`sdk/patches/llama-hexagon-release-sessions.patch:L1-L19`](../../../../OSS/GenieX/sdk/patches/llama-hexagon-release-sessions.patch#L1-L19) | .patch file, 62 lines; inspect its callers and package contract. |
| [`sdk/patches/llama-opencl-adreno-cpy-constreg.patch:L1-L19`](../../../../OSS/GenieX/sdk/patches/llama-opencl-adreno-cpy-constreg.patch#L1-L19) | .patch file, 95 lines; inspect its callers and package contract. |
| [`sdk/patches/llama-opencl-adreno-f16-mrow-wgsize.patch:L1-L19`](../../../../OSS/GenieX/sdk/patches/llama-opencl-adreno-f16-mrow-wgsize.patch#L1-L19) | .patch file, 19 lines; inspect its callers and package contract. |
| [`sdk/patches/llama-opencl-adreno-xmem-gemm-off.patch:L1-L13`](../../../../OSS/GenieX/sdk/patches/llama-opencl-adreno-xmem-gemm-off.patch#L1-L13) | .patch file, 13 lines; inspect its callers and package contract. |
| [`third-party/geniex-qairt`](../../../../OSS/GenieX/third-party/geniex-qairt) | Submodule gitlink; inspect the pinned nested repository separately. |
| [`third-party/llama.cpp`](../../../../OSS/GenieX/third-party/llama.cpp) | Submodule gitlink; inspect the pinned nested repository separately. |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
