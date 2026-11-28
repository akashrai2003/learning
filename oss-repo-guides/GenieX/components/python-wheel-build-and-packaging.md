# Python Wheel Build And Packaging

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 11

## Responsibility and boundaries

Python Wheel Build And Packaging groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/python/.gitignore:L1-L10`](../../../../OSS/GenieX/bindings/python/.gitignore#L1-L10) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/python/.gitignore:L1-L10`](../../../../OSS/GenieX/bindings/python/.gitignore#L1-L10) | extensionless file, 10 lines; inspect its callers and package contract. |
| [`bindings/python/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/bindings/python/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@rules_python//python:defs.bzl", "py_library") |
| [`bindings/python/BUILD.md:L1-L19`](../../../../OSS/GenieX/bindings/python/BUILD.md#L1-L19) | Sections: L1 Python Bindings — Build & Development; L7 Artifact layout; L40 Install sources; L43 From PyPI (stable releases); L48 From TestPyPI (pre-release tags are auto-published) |
| [`bindings/python/LICENSE:L1-L19`](../../../../OSS/GenieX/bindings/python/LICENSE#L1-L19) | extensionless file, 29 lines; inspect its callers and package contract. |
| [`bindings/python/MANIFEST.in:L1-L9`](../../../../OSS/GenieX/bindings/python/MANIFEST.in#L1-L9) | .in file, 9 lines; inspect its callers and package contract. |
| [`bindings/python/README.md:L1-L19`](../../../../OSS/GenieX/bindings/python/README.md#L1-L19) | Sections: L1 geniex; L6 Install; L20 or, e.g.:; L21 pip install geniex-llama-cpp; L49 Library usage |
| [`bindings/python/_geniex_backend.py:L1-L19`](../../../../OSS/GenieX/bindings/python/_geniex_backend.py#L1-L19) | .py file, 44 lines; inspect its callers and package contract. |
| [`bindings/python/_sdk_fetch.py:L52-L72`](../../../../OSS/GenieX/bindings/python/_sdk_fetch.py#L52-L72) | Declarations: class _RangeNotSupported (L54); class _ZIP64NotSupported (L58); def _detect_platform (L62); def _tty (L86); def _try_download (L97); def _stream_with_progress (L106); … 11 more |
| [`bindings/python/_shared_setup.py:L20-L40`](../../../../OSS/GenieX/bindings/python/_shared_setup.py#L20-L40) | Declarations: def _release_tag (L22); def run_setup (L28) — Drive ``setuptools.setup`` with an install-time SDK fetch. |
| [`bindings/python/pyproject.toml:L1-L19`](../../../../OSS/GenieX/bindings/python/pyproject.toml#L1-L19) | Build/config artifact; begins: # In-tree wrapper backend; see _geniex_backend.py and GH #538. tomli is; # in `requires` so the isolated build |
| [`bindings/python/setup.py:L1-L19`](../../../../OSS/GenieX/bindings/python/setup.py#L1-L19) | .py file, 20 lines; inspect its callers and package contract. |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
