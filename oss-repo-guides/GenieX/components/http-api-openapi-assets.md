# Http Api Openapi Assets

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 16

## Responsibility and boundaries

Http Api Openapi Assets groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/server/docs/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/server/docs/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/server/docs/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/server/docs/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library", "go_test") |
| [`cli/server/docs/package_test.go:L6-L8`](../../../../OSS/GenieX/cli/server/docs/package_test.go#L6-L8) | Declarations: func TestPackageBuilds(t *testing.T) {} (L8) |
| [`cli/server/docs/swagger.go:L19-L39`](../../../../OSS/GenieX/cli/server/docs/swagger.go#L19-L39) | Declarations: type embedFileSystem struct { (L21); func (e embedFileSystem) Exists(prefix string, path string) bool { (L25); func getSwaggerSubFS() fs.FS { (L33); func SwaggerYAMLHandler() gin.HandlerFunc { (L40) |
| [`cli/server/docs/swagger.yaml:L1-L19`](../../../../OSS/GenieX/cli/server/docs/swagger.yaml#L1-L19) | Build/config artifact; begins: openapi: 3.0.3; info: |
| [`cli/server/docs/ui/favicon-16x16.png`](../../../../OSS/GenieX/cli/server/docs/ui/favicon-16x16.png) | Binary asset (420 bytes); trace its packaging or documentation consumer. |
| [`cli/server/docs/ui/favicon-32x32.png`](../../../../OSS/GenieX/cli/server/docs/ui/favicon-32x32.png) | Binary asset (966 bytes); trace its packaging or documentation consumer. |
| [`cli/server/docs/ui/index.css:L1-L16`](../../../../OSS/GenieX/cli/server/docs/ui/index.css#L1-L16) | .css file, 16 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/index.html:L1-L19`](../../../../OSS/GenieX/cli/server/docs/ui/index.html#L1-L19) | .html file, 19 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/oauth2-redirect.html:L1-L19`](../../../../OSS/GenieX/cli/server/docs/ui/oauth2-redirect.html#L1-L19) | .html file, 79 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-initializer.js:L1-L19`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-initializer.js#L1-L19) | .js file, 20 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-ui-bundle.js:L1-L3`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-bundle.js#L1-L3) | .js file, 3 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-ui-es-bundle-core.js:L1-L3`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-es-bundle-core.js#L1-L3) | .js file, 3 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-ui-es-bundle.js:L1-L3`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-es-bundle.js#L1-L3) | .js file, 3 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-ui-standalone-preset.js:L1-L3`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-standalone-preset.js#L1-L3) | .js file, 3 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-ui.css:L1-L3`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-ui.css#L1-L3) | .css file, 3 lines; inspect its callers and package contract. |
| [`cli/server/docs/ui/swagger-ui.js:L1-L2`](../../../../OSS/GenieX/cli/server/docs/ui/swagger-ui.js#L1-L2) | .js file, 2 lines; inspect its callers and package contract. |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
