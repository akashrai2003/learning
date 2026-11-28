# Cli Terminal Sdk And Process Common

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 12

## Responsibility and boundaries

Cli Terminal Sdk And Process Common groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/cmd/geniex/common/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/cmd/geniex/common/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/cmd/geniex/common/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/cmd/geniex/common/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test") |
| [`cli/cmd/geniex/common/console_other.go:L6-L8`](../../../../OSS/GenieX/cli/cmd/geniex/common/console_other.go#L6-L8) | Declarations: func EnableUTF8Console() {} (L8) |
| [`cli/cmd/geniex/common/console_windows.go:L10-L19`](../../../../OSS/GenieX/cli/cmd/geniex/common/console_windows.go#L10-L19) | Declarations: func EnableUTF8Console() { (L12) |
| [`cli/cmd/geniex/common/error.go:L157-L172`](../../../../OSS/GenieX/cli/cmd/geniex/common/error.go#L157-L172) | Declarations: func PrintError(err error) { (L159) |
| [`cli/cmd/geniex/common/error_test.go:L15-L35`](../../../../OSS/GenieX/cli/cmd/geniex/common/error_test.go#L15-L35) | Declarations: func hintFor(err error) string { (L17); func TestUnsupportedOperationHint(t *testing.T) { (L26); func TestCPUUnsupportedHintWins(t *testing.T) { (L40) |
| [`cli/cmd/geniex/common/log.go:L26-L46`](../../../../OSS/GenieX/cli/cmd/geniex/common/log.go#L26-L46) | Declarations: func ApplySlog() { (L28); func ApplyLogLevel() { (L45) |
| [`cli/cmd/geniex/common/process.go:L27-L47`](../../../../OSS/GenieX/cli/cmd/geniex/common/process.go#L27-L47) | Declarations: type Processor struct { (L29); func (p *Processor) Process() error { (L44); func (p *Processor) parseFiles(prompt string) (string, []string, []string, error) { (L175); func (p *Processor) fsmEvent(token string) { (L209); func (p *Processor) printProfile(pd geniex_sdk.ProfileData) { (L242) |
| [`cli/cmd/geniex/common/process_test.go:L17-L37`](../../../../OSS/GenieX/cli/cmd/geniex/common/process_test.go#L17-L37) | Declarations: func TestProcessContextLengthExceeded(t *testing.T) { (L19); func TestParseFiles(t *testing.T) { (L108); func TestFSMEventThinkFormatting(t *testing.T) { (L194); func TestFSMEventRestoredThinkOpener(t *testing.T) { (L236); func TestProcessResetsThinkFormatting(t *testing.T) { (L260); func captureProcessorOutput(t *testing.T, run func()) string { (L286); … 2 more |
| [`cli/cmd/geniex/common/repl.go:L24-L44`](../../../../OSS/GenieX/cli/cmd/geniex/common/repl.go#L24-L44) | Declarations: type Repl struct { (L26); func (r *Repl) GetPrompt() (string, error) { (L38); func (r *Repl) Close() { (L153) |
| [`cli/cmd/geniex/common/sdk.go:L13-L24`](../../../../OSS/GenieX/cli/cmd/geniex/common/sdk.go#L13-L24) | Declarations: func InitSDK() error { (L15) |
| [`cli/cmd/geniex/common/util_linux.go:L8-L17`](../../../../OSS/GenieX/cli/cmd/geniex/common/util_linux.go#L8-L17) | Declarations: func GetTerminalWidth() int { (L10) |
| [`cli/cmd/geniex/common/util_windows.go:L10-L21`](../../../../OSS/GenieX/cli/cmd/geniex/common/util_windows.go#L10-L21) | Declarations: func GetTerminalWidth() int { (L12) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
