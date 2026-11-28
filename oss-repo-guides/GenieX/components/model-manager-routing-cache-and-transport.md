# Model Manager Routing Cache And Transport

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 16

## Responsibility and boundaries

Model Manager Routing Cache And Transport groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/.gitignore:L1-L1`](../../../../OSS/GenieX/sdk/model-manager/.gitignore#L1-L1) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/.gitignore:L1-L1`](../../../../OSS/GenieX/sdk/model-manager/.gitignore#L1-L1) | extensionless file, 1 lines; inspect its callers and package contract. |
| [`sdk/model-manager/Cargo.lock:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/Cargo.lock#L1-L19) | .lock file, 2306 lines; inspect its callers and package contract. |
| [`sdk/model-manager/Cargo.toml:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/Cargo.toml#L1-L19) | Build/config artifact; begins: [package]; name = "model-manager" |
| [`sdk/model-manager/include/geniex_model.h:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/include/geniex_model.h#L1-L19) | .h file, 517 lines; inspect its callers and package contract. |
| [`sdk/model-manager/include/geniex_model.ld:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/include/geniex_model.ld#L1-L19) | .ld file, 21 lines; inspect its callers and package contract. |
| [`sdk/model-manager/src/config.rs:L6-L26`](../../../../OSS/GenieX/sdk/model-manager/src/config.rs#L6-L26) | Declarations: pub struct StoreConfig { (L8); pub fn from_env() -> Self { (L13); pub fn new(data_dir: PathBuf) -> Self { (L22); pub fn ai_hub_cache_dir(&self) -> PathBuf { (L26); pub fn models_dir(&self) -> PathBuf { (L30); pub fn model_dir(&self, name: &str) -> PathBuf { (L34); … 11 more |
| [`sdk/model-manager/src/error.rs:L4-L24`](../../../../OSS/GenieX/sdk/model-manager/src/error.rs#L4-L24) | Declarations: pub type Result<T> = std::result::Result<T, Error>; (L6); pub enum Error { (L10); pub fn invalid_url(context: impl Into<String>, source: url::ParseError) -> Self { (L84); pub fn parse_manifest<'a, T: serde::Deserialize<'a>>( (L92) |
| [`sdk/model-manager/src/host.rs:L3-L23`](../../../../OSS/GenieX/sdk/model-manager/src/host.rs#L3-L23) | Declarations: pub fn detect_chipset() -> Option<String> { (L5); pub(crate) fn cpu_name_to_chipset_alias(brand: String) -> Option<String> { (L26); fn extract_oryon_sku(brand: &str) -> Option<String> { (L38); fn is_oryon_sku(tok: &str) -> bool { (L48); pub(super) fn detect_gpu_chipset() -> Option<String> { (L89); fn query_qualcomm_display_subkey() -> Option<String> { (L95); … 22 more |
| [`sdk/model-manager/src/lib.rs:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/src/lib.rs#L1-L19) | .rs file, 21 lines; inspect its callers and package contract. |
| [`sdk/model-manager/src/logging.rs:L8-L28`](../../../../OSS/GenieX/sdk/model-manager/src/logging.rs#L8-L28) | Declarations: pub enum Level { (L10); pub type LogFn = fn(Level, &str); (L18); pub fn set_sink(f: LogFn) { (L23); pub fn log(level: Level, msg: &str) { (L27); pub fn warn(msg: &str) { (L35) |
| [`sdk/model-manager/src/model_ref.rs:L8-L28`](../../../../OSS/GenieX/sdk/model-manager/src/model_ref.rs#L8-L28) | Declarations: pub struct ModelRef { (L10); pub fn parse(s: &str) -> Result<Self> { (L18); pub fn validate_name(name: &str) -> Result<()> { (L33); pub(crate) fn canonicalize_model_name(name: &str) -> String { (L50); pub(crate) fn aihub_display_name_from_repo(model_name: &str) -> Option<&str> { (L61); pub fn is_docker_hub_reference(name: &str) -> bool { (L78); … 7 more |
| [`sdk/model-manager/src/pull.rs:L27-L47`](../../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L27-L47) | Declarations: pub struct PullRequest { (L29); pub enum PullIntent { (L37); pub enum Hub { (L62); pub struct PullTarget { (L73); pub fn resolve(self, raw: &str, target: PullTarget) -> Result<(String, PullIntent)> { (L84); pub async fn pull(store: &Store, mut req: PullRequest) -> Result<()> { (L133); … 12 more |
| [`sdk/model-manager/src/query.rs:L13-L33`](../../../../OSS/GenieX/sdk/model-manager/src/query.rs#L13-L33) | Declarations: pub struct QuantCandidate { (L15); pub struct ModelQuery { (L21); pub async fn query(store: &Store, mut req: PullRequest) -> Result<ModelQuery> { (L28); fn model_query_from_plan(model_name: String, plan: Plan) -> ModelQuery { (L34); fn candidates(quants: &[(&str, i64)]) -> Vec<String> { (L67); fn sorts_priority_first_then_size() { (L82) |
| [`sdk/model-manager/src/store.rs:L15-L35`](../../../../OSS/GenieX/sdk/model-manager/src/store.rs#L15-L35) | Declarations: pub struct ModelPaths { (L17); pub struct Store { (L37); pub fn new(cfg: StoreConfig) -> Result<Self> { (L42); pub fn config(&self) -> &StoreConfig { (L47); pub fn with_model_lock<T>(&self, name: &str, f: impl FnOnce() -> Result<T>) -> Result<T> (L51); pub async fn with_model_lock_async<F, Fut, T>(&self, name: &str, f: F) -> Result<T> (L56); … 31 more |
| [`sdk/model-manager/src/test_support.rs:L18-L38`](../../../../OSS/GenieX/sdk/model-manager/src/test_support.rs#L18-L38) | Declarations: pub fn fast_transport_config() -> TransportConfig { (L20); pub fn fast_transport() -> Arc<dyn HttpTransport> { (L30); pub fn make_body(n: usize, seed: u8) -> Vec<u8> { (L34); pub fn deflate_raw(data: &[u8]) -> Vec<u8> { (L40); pub fn parse_range(req: &Request) -> (usize, usize) { (L46); pub fn range_slice(body: &[u8], req: &Request) -> ResponseTemplate { (L60); … 18 more |
| [`sdk/model-manager/src/transport.rs:L18-L38`](../../../../OSS/GenieX/sdk/model-manager/src/transport.rs#L18-L38) | Declarations: pub struct HeadInfo { (L20); pub trait HttpTransport: Send + Sync { (L25); async fn head(&self, url: &Url, auth: Option<&str>) -> Result<HeadInfo>; (L26); async fn get_range( (L29); pub(crate) async fn fetch_capped( (L39); pub struct TransportConfig { (L63); … 15 more |

## Pull lifecycle: resolve, plan, fetch, publish

The Rust model manager separates a user's model reference from the provider that can supply it. Start with [`Hub::resolve`](../../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L60-L130): `auto` can route recognized Qualcomm AI Hub names or Docker references, while explicit hub choices become typed `PullIntent` variants. The result contains a canonical model name plus the provider-specific intent; it is not yet a file list. [`ModelRef`](../../../../OSS/GenieX/sdk/model-manager/src/model_ref.rs#L8-L60) handles the independent name/precision grammar, so follow both when debugging a repository name with a quant suffix.

`pull` prepares the matching `ModelSource` and HTTP transport, then hands off to `pull_with_source` ([`pull.rs`](../../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L133-L201)). A source's `plan()` describes the files and manifest. The manager acquires an exclusive per-model lock, creates `.inflight/`, merges already-installed precision metadata when appropriate, filters files that can resume, checks available disk space, and submits the remaining transfers to the executor. Only after every planned file succeeds does it write a staged manifest and rename it to `geniex.json`; then it removes resume markers and the in-flight directory. This ordering is the cache's publication invariant: a listing should not treat a partially fetched model as complete.

[`Store`](../../../../OSS/GenieX/sdk/model-manager/src/store.rs#L16-L77) owns filesystem layout and per-model locking. Its listing code skips `.inflight` entries and ignores corrupted manifests with a warning ([`store.rs`](../../../../OSS/GenieX/sdk/model-manager/src/store.rs#L79-L121)). `remove(name:quant)` updates a manifest and deletes only that quant's file unless it is the final quant; shared assets and other variants remain. This is why model identity and precision are parsed before destructive operations.

## Provider and transfer boundaries

`PullIntent` selects one source adapter: Hugging Face, ModelScope, AI Hub, Docker Hub, or local filesystem. Each adapter owns provider-specific discovery/authentication and returns a common file plan; generic transport and executor layers own byte movement and resumability. Read [`ModelSource` implementations](../../../../OSS/GenieX/sdk/model-manager/src/source/mod.rs#L1-L160) with [`HttpTransport`](../../../../OSS/GenieX/sdk/model-manager/src/transport.rs#L18-L82), then follow the executor module and [`resume`](../../../../OSS/GenieX/sdk/model-manager/src/executor/resume.rs#L1-L83). Keep provider URL rules out of the generic transfer loop, and keep generic retry/partial-file rules out of provider adapters.

Progress crosses the layers as a callback. The Python and Go surfaces translate that callback into their language-native event types, while Rust reports transfer progress. When tracing a cancellation or a missing final file, locate where the callback is called, whether the current chunk is persisted, and what `.inflight/` state remains for the next run. Do not infer restart safety from the existence of a temporary file; read the resume marker validation.

## Public API path and review exercise

Python [`ensure_cached`](../../../../OSS/GenieX/bindings/python/geniex/model_manager.py#L535-L569) and the CLI model commands both reach the Rust manager through the C ABI declared in [`geniex_model.h`](../../../../OSS/GenieX/sdk/model-manager/include/geniex_model.h#L1-L150). The language layer handles user prompts/progress; Rust owns source resolution, locking, transfer, and manifest consistency. On return, Python's `ModelPaths` and Go's equivalent identify the paths and metadata that model creation consumes.

Trace one pull by recording: raw input, canonical name, selected `Hub`, `PullIntent`, source plan, downloaded files, manifest changes, and the returned `ModelPaths`. Then study failure injection around transport/range handling and test fixtures in `sdk/model-manager/src/test_support.rs` and the focused module tests. A valuable bug review asks whether two concurrent pulls for the same canonical model can publish mixed manifests and whether a canceled transfer can be resumed without accepting a corrupt partial chunk.

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 21: Offline document assistant: retrieval and resource ownership](../../../originals/edge-inference-roadmap/weeks/week-21.md)

### Combined weekly plans
- [Week 31: Edge lifecycle, sustained load and optional accelerator survey](../../../weeks/week-31.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
