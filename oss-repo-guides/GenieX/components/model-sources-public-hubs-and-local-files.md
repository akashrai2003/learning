# Model Sources Public Hubs And Local Files

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 6

## Responsibility and boundaries

Model Sources Public Hubs And Local Files groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/src/source/dockerhub.rs:L53-L73`](../../../../OSS/GenieX/sdk/model-manager/src/source/dockerhub.rs#L53-L73) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/src/source/dockerhub.rs:L53-L73`](../../../../OSS/GenieX/sdk/model-manager/src/source/dockerhub.rs#L53-L73) | Declarations: pub struct DockerHubConfig { (L55); fn default() -> Self { (L62); pub struct DockerHubSource { (L71); pub fn new(repo: String, reference: String, transport: Arc<dyn HttpTransport>) -> Result (L81); pub fn with_config( (L85); async fn fetch_token(&self) -> Option<String> { (L107); … 21 more |
| [`sdk/model-manager/src/source/hf.rs:L20-L40`](../../../../OSS/GenieX/sdk/model-manager/src/source/hf.rs#L20-L40) | Declarations: pub struct HfSource { (L22); pub fn with_endpoint_and_transport( (L31); fn api_url(&self) -> Result<Url> { (L49); fn file_url(&self, name: &str) -> Result<Url> { (L55); async fn fetch_small(&self, url: &Url) -> Result<Vec<u8>> { (L61); async fn read(&self, name: &str) -> Result<Vec<u8>> { (L74); … 10 more |
| [`sdk/model-manager/src/source/localfs.rs:L29-L49`](../../../../OSS/GenieX/sdk/model-manager/src/source/localfs.rs#L29-L49) | Declarations: enum LocalKind { (L31); fn detect_local_kind(path: &Path) -> Result<LocalKind> { (L37); fn has_extension(path: &Path, ext: &str) -> bool { (L88); fn list_files(dir: &Path) -> Result<Vec<(String, u64)>> { (L95); pub struct LocalFsSource { (L111); pub fn new(source_dir: PathBuf, model_name: String, hint: ManifestHint) -> Self { (L118); … 23 more |
| [`sdk/model-manager/src/source/mod.rs:L28-L48`](../../../../OSS/GenieX/sdk/model-manager/src/source/mod.rs#L28-L48) | Declarations: pub(crate) trait RepoFiles: Sync { (L30); async fn read(&self, name: &str) -> Result<Vec<u8>>; (L31); async fn header_quant(&self, name: &str, size: u64) -> Option<String>; (L32); pub(crate) async fn resolve_manifest( (L36); pub(crate) fn basename(path: &str) -> &str { (L75); pub(crate) fn files_for_manifest( (L79); … 6 more |
| [`sdk/model-manager/src/source/modelscope.rs:L27-L47`](../../../../OSS/GenieX/sdk/model-manager/src/source/modelscope.rs#L27-L47) | Declarations: pub struct ModelScopeSource { (L29); pub fn new( (L41); pub fn with_endpoint( (L51); fn api_url(&self) -> Result<Url> { (L72); fn file_url(&self, name: &str) -> Result<Url> { (L81); async fn fetch_small(&self, url: &Url) -> Result<Vec<u8>> { (L95); … 16 more |
| [`sdk/model-manager/src/source/zip.rs:L28-L48`](../../../../OSS/GenieX/sdk/model-manager/src/source/zip.rs#L28-L48) | Declarations: pub enum Method { (L30); pub struct ZipEntry { (L36); pub async fn fetch_central_directory( (L46); fn find_eocd(buf: &[u8]) -> Option<usize> { (L298); fn read_u16(buf: &[u8], off: usize) -> u16 { (L308); fn read_u32(buf: &[u8], off: usize) -> u32 { (L312); … 20 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
