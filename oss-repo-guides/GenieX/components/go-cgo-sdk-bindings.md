# Go Cgo Sdk Bindings

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 12

## Responsibility and boundaries

The Go package converts idiomatic values into C structs/buffers, handles callbacks, and frees C allocations correctly.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/go/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/bindings/go/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/go/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/bindings/go/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test") |
| [`bindings/go/common.go:L14-L34`](../../../../OSS/GenieX/bindings/go/common.go#L14-L34) | Declarations: type ProfileData struct { (L16); func (p ProfileData) CachedPromptTokens() int64 { (L31); func (p ProfileData) TotalTokens() int64 { (L35); func (p ProfileData) TotalTimeUs() int64 { (L39); func newProfileDataFromCPtr(c C.geniex_ProfileData) ProfileData { (L44); type DecideOption struct { (L65); … 22 more |
| [`bindings/go/common_test.go:L15-L35`](../../../../OSS/GenieX/bindings/go/common_test.go#L15-L35) | Declarations: func TestCStringIfSet(t *testing.T) { (L17); func TestProfileDataPromptTokens(t *testing.T) { (L32); func TestParallelToolCallsFFI(t *testing.T) { (L42); func TestChatMessageReasoningContentFFI(t *testing.T) { (L58); func TestOnTokenCallbackDispatch(t *testing.T) { (L86) |
| [`bindings/go/crash_handler.c:L67-L78`](../../../../OSS/GenieX/bindings/go/crash_handler.c#L67-L78) | Declarations: struct sigaction sa; (L69) |
| [`bindings/go/device.go:L70-L90`](../../../../OSS/GenieX/bindings/go/device.go#L70-L90) | Declarations: func ResolvePowerMode(mode string) (PowerMode, error) { (L72); type ResolveDeviceInput struct { (L83); func (rdi ResolveDeviceInput) toCPtr() *C.geniex_ResolveDeviceInput { (L90); func freeResolveDeviceInput(cPtr *C.geniex_ResolveDeviceInput) { (L101); type ResolveDeviceOutput struct { (L111); func newResolveDeviceOutputFromCPtr(c *C.geniex_ResolveDeviceOutput) ResolveDeviceOutput (L117); … 2 more |
| [`bindings/go/go.mod:L1-L3`](../../../../OSS/GenieX/bindings/go/go.mod#L1-L3) | Build/config artifact; begins: module github.com/qualcomm/GenieX/bindings/go |
| [`bindings/go/helpers.go:L21-L41`](../../../../OSS/GenieX/bindings/go/helpers.go#L21-L41) | Declarations: func free(ptr unsafe.Pointer) { (L23); func cMalloc(size C.size_t) unsafe.Pointer { (L30); func cStringIfSet(s string) *C.char { (L39); func cCString(s string) *C.char  { return C.CString(s) } (L48); func cGoString(p *C.char) string { return C.GoString(p) } (L49); func cFreeIfSet(p unsafe.Pointer) { (L51); … 7 more |
| [`bindings/go/llm.go:L32-L52`](../../../../OSS/GenieX/bindings/go/llm.go#L32-L52) | Declarations: type ToolCall struct { (L34); func (tcs toolCalls) toCPtr() (*C.geniex_ToolCall, C.int32_t) { (L42); func freeToolCalls(cPtr *C.geniex_ToolCall, count C.int32_t) { (L59); type LlmCreateInput struct { (L72); func (lci LlmCreateInput) toCPtr() *C.geniex_LlmCreateInput { (L80); func freeLlmCreateInput(cPtr *C.geniex_LlmCreateInput) { (L92); … 34 more |
| [`bindings/go/ml.go:L35-L55`](../../../../OSS/GenieX/bindings/go/ml.go#L35-L55) | Declarations: func (s SDKError) Error() string { (L37); func SDKErrorCode(err error) int32 { (L42); func Init() error { (L71); func DeInit() { (L80); func Version() string { (L84); func SetLog(enable bool) { (L88); … 18 more |
| [`bindings/go/model_manager.go:L34-L54`](../../../../OSS/GenieX/bindings/go/model_manager.go#L34-L54) | Declarations: func (t ModelType) String() string { (L36); func ParseModelType(s string) (ModelType, bool) { (L49); func SplitNamePrecision(arg string) (string, string) { (L68); func JoinNamePrecision(name, precision string) string { (L82); func ResolveHub(name string, hub HubSource) (HubSource, error) { (L107); type FileProgress struct { (L118); … 26 more |
| [`bindings/go/model_manager_test.go:L6-L26`](../../../../OSS/GenieX/bindings/go/model_manager_test.go#L6-L26) | Declarations: func TestSplitNamePrecision(t *testing.T) { (L8); func TestJoinNamePrecision(t *testing.T) { (L34) |
| [`bindings/go/vlm.go:L20-L40`](../../../../OSS/GenieX/bindings/go/vlm.go#L20-L40) | Declarations: type VlmCreateInput struct { (L22); func (vci VlmCreateInput) toCPtr() *C.geniex_VlmCreateInput { (L32); func freeVlmCreateInput(cPtr *C.geniex_VlmCreateInput) { (L46); type VlmContent struct { (L68); func (vcs vlmContents) toCPtr() (*C.geniex_VlmContent, C.int64_t) { (L75); func freeVlmContents(cPtr *C.geniex_VlmContent, count C.int64_t) { (L91); … 24 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
