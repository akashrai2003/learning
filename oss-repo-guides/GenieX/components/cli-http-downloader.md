# Cli Http Downloader

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 3

## Responsibility and boundaries

Cli Http Downloader groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/internal/downloader/BUILD.bazel:L1-L18`](../../../../OSS/GenieX/cli/internal/downloader/BUILD.bazel#L1-L18) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/internal/downloader/BUILD.bazel:L1-L18`](../../../../OSS/GenieX/cli/internal/downloader/BUILD.bazel#L1-L18) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library", "go_test") |
| [`cli/internal/downloader/http.go:L18-L38`](../../../../OSS/GenieX/cli/internal/downloader/http.go#L18-L38) | Declarations: type HTTPDownloader struct { (L20); func NewDownloader() *HTTPDownloader { (L35); func proxyDialFunc(timeout time.Duration) fasthttp.DialFunc { (L53); func proxyEnv(names ...string) string { (L62); func sameHost(a, b string) bool { (L73); func (d *HTTPDownloader) DownloadChunk(ctx context.Context, reqURL string, offset, limit (L85); … 1 more |
| [`cli/internal/downloader/http_test.go:L17-L37`](../../../../OSS/GenieX/cli/internal/downloader/http_test.go#L17-L37) | Declarations: func TestSameHost(t *testing.T) { (L19); func redirectServer(t *testing.T, targetHost string) (origin *httptest.Server, target *h (L39); func TestDownloadChunk_CrossHostRedirectStripsAuth(t *testing.T) { (L64); func TestDownloadChunk_SameHostRedirectPreservesAuth(t *testing.T) { (L84); func TestDownloadChunk_RetriesOnNonTimeoutError(t *testing.T) { (L101); func TestDownloadChunk_HonorsHTTPProxyEnv(t *testing.T) { (L135) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
