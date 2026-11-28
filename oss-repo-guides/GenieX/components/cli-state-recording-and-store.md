# Cli State Recording And Store

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 8

## Responsibility and boundaries

Cli State Recording And Store groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/internal/record/BUILD.bazel:L1-L17`](../../../../OSS/GenieX/cli/internal/record/BUILD.bazel#L1-L17) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/internal/record/BUILD.bazel:L1-L17`](../../../../OSS/GenieX/cli/internal/record/BUILD.bazel#L1-L17) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library", "go_test") |
| [`cli/internal/record/package_test.go:L6-L8`](../../../../OSS/GenieX/cli/internal/record/package_test.go#L6-L8) | Declarations: func TestPackageBuilds(t *testing.T) {} (L8) |
| [`cli/internal/record/record.go:L13-L33`](../../../../OSS/GenieX/cli/internal/record/record.go#L13-L33) | Declarations: type Recorder struct { (L15); func NewRecorder(outputFile string) (*Recorder, error) { (L20); func (r *Recorder) Run() error { (L49); func (r *Recorder) Stop() error { (L53); func (r *Recorder) GetOutputFile() string { (L62) |
| [`cli/internal/record/stream_record.go:L16-L36`](../../../../OSS/GenieX/cli/internal/record/stream_record.go#L16-L36) | Declarations: type StreamRecorder struct { (L18); func NewStreamRecorder() (*StreamRecorder, error) { (L23); func (sr *StreamRecorder) Start() error { (L75); func (sr *StreamRecorder) ReadFloat32(buffer []float32) (int, error) { (L79); func (sr *StreamRecorder) Stop() error { (L99) |
| [`cli/internal/store/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/internal/store/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test") |
| [`cli/internal/store/config.go:L29-L49`](../../../../OSS/GenieX/cli/internal/store/config.go#L29-L49) | Declarations: func (s *Store) configPath() string { (L31); func (s *Store) loadConfig() (map[string]string, error) { (L37); func (s *Store) saveConfig(cfg map[string]string) error { (L56); func (s *Store) ConfigGet(key string) (string, bool, error) { (L82); func (s *Store) ConfigSet(key, value string) error { (L95); func (s *Store) ConfigList() (map[string]string, error) { (L111); … 1 more |
| [`cli/internal/store/manager.go:L18-L38`](../../../../OSS/GenieX/cli/internal/store/manager.go#L18-L38) | Declarations: type Store struct { (L20); func Get() *Store { (L31); func (s *Store) init() { (L37); func fatal(what string, err error) { (L56); func (s *Store) DataPath() string { (L65) |
| [`cli/internal/store/package_test.go:L6-L8`](../../../../OSS/GenieX/cli/internal/store/package_test.go#L6-L8) | Declarations: func TestPackageBuilds(t *testing.T) {} (L8) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
