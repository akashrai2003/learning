# Http Api Service And Wire Types

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 8

## Responsibility and boundaries

Http Api Service And Wire Types groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/server/service/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/server/service/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/server/service/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/server/service/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test") |
| [`cli/server/service/keepalive.go:L23-L43`](../../../../OSS/GenieX/cli/server/service/keepalive.go#L23-L43) | Declarations: func resolveDraftModelPath(draft string) (string, error) { (L25); func ResolveModelParam(runtimeID, modelName string, reqNCtx, reqNgl int32, reqCompute, r (L44); func KeepAliveGet[T any](name string, param types.ModelParam, session utils.SessionKey)  (L98); type keepAliveService struct { (L116); type keepable interface { (L131); type resettable interface { (L135); … 10 more |
| [`cli/server/service/keepalive_test.go:L22-L42`](../../../../OSS/GenieX/cli/server/service/keepalive_test.go#L22-L42) | Declarations: func TestResolveModelParam_PassesLlamaCppValuesThrough(t *testing.T) { (L24); func TestResolveModelParam_NpuAliasResolvesDevice(t *testing.T) { (L39); func TestResolveModelParam_CpuAliasZeroesGpuLayers(t *testing.T) { (L54); func TestResolveModelParam_NonLlamaCppZeroesNCtx(t *testing.T) { (L67); func TestResolveModelParam_PowerModeResolves(t *testing.T) { (L82); func TestResolveModelParam_InvalidPowerMode(t *testing.T) { (L94); … 6 more |
| [`cli/server/service/service.go:L13-L28`](../../../../OSS/GenieX/cli/server/service/service.go#L13-L28) | Declarations: func Init() { (L15); func Chipset() string { (L22); func DeInit() { (L26) |
| [`cli/server/types/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/server/types/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test") |
| [`cli/server/types/model.go:L10-L29`](../../../../OSS/GenieX/cli/server/types/model.go#L10-L29) | Declarations: type ModelParam struct { (L12); type SpecParam struct { (L23) |
| [`cli/server/types/response_metadata.go:L11-L26`](../../../../OSS/GenieX/cli/server/types/response_metadata.go#L11-L26) | Declarations: type ResponseMetadata struct { (L13); func NewResponseMetadata(prefix, model string) ResponseMetadata { (L20) |
| [`cli/server/types/response_metadata_test.go:L13-L33`](../../../../OSS/GenieX/cli/server/types/response_metadata_test.go#L13-L33) | Declarations: func TestNewResponseMetadata(t *testing.T) { (L15); func TestResponseMetadataJSON(t *testing.T) { (L42) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
