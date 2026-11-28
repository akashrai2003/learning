# Cli Config And Chipset Policy

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 5

## Responsibility and boundaries

Cli Config And Chipset Policy groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/internal/config/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/internal/config/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/internal/config/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/internal/config/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library", "go_test") |
| [`cli/internal/config/chipset.go:L27-L47`](../../../../OSS/GenieX/cli/internal/config/chipset.go#L27-L47) | Declarations: func ChipsetDefaults(compute string, ubatch int32, chipset string) (string, int32) { (L29) |
| [`cli/internal/config/chipset_test.go:L6-L26`](../../../../OSS/GenieX/cli/internal/config/chipset_test.go#L6-L26) | Declarations: func TestChipsetDefaults(t *testing.T) { (L8) |
| [`cli/internal/config/config.go:L12-L32`](../../../../OSS/GenieX/cli/internal/config/config.go#L12-L32) | Declarations: type Config struct { (L14); func init() { (L48); func Get() *Config { (L64); func resolveHFToken(geniexToken string) string { (L71) |
| [`cli/internal/config/config_test.go:L10-L30`](../../../../OSS/GenieX/cli/internal/config/config_test.go#L10-L30) | Declarations: func TestResolveHFToken_GenieXPreferredOverHFToken(t *testing.T) { (L12); func TestResolveHFToken_UsesHFTokenWhenGenieXMissing(t *testing.T) { (L21); func TestResolveHFToken_UsesDefaultTokenFileWhenEnvMissing(t *testing.T) { (L30); func TestResolveHFToken_EmptyWhenNoSourceAvailable(t *testing.T) { (L50); func TestGet_GenieXHFTokenBeatsHFToken(t *testing.T) { (L65); func TestGet_HFTokenUsedWhenGenieXUnset(t *testing.T) { (L76) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
