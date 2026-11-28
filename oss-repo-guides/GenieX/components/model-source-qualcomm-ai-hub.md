# Model Source Qualcomm Ai Hub

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 5

## Responsibility and boundaries

Model Source Qualcomm Ai Hub groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/src/source/ai_hub/catalog.rs:L20-L40`](../../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/catalog.rs#L20-L40) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/src/source/ai_hub/catalog.rs:L20-L40`](../../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/catalog.rs#L20-L40) | Declarations: fn host_ostypes() -> Option<&'static [&'static str]> { (L22); fn filter_chipsets_for_host(plat: &PlatformInfo, allowed: &[&str]) -> Vec<ChipsetInfo> { (L45); pub async fn list_supported_chipsets(cfg: &AiHubConfig) -> Result<Vec<ChipsetInfo>> { (L65); pub struct HubModel { (L77); pub async fn list_hub_models(cfg: &AiHubConfig, chipset: Option<&str>) -> Result<Vec<Hub (L85); fn select_hub_models(manifest: ReleaseManifest, device_chipset: Option<&str>) -> Vec<Hub (L100); … 16 more |
| [`sdk/model-manager/src/source/ai_hub/dto.rs:L9-L29`](../../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/dto.rs#L9-L29) | Declarations: pub struct ReleaseManifest { (L11); pub struct ManifestModelEntry { (L20); pub struct ManifestUrls { (L39); pub struct InfoJson { (L48); pub struct ModelReleaseAssets { (L61); pub struct AssetDetails { (L70); … 5 more |
| [`sdk/model-manager/src/source/ai_hub/index.rs:L24-L44`](../../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/index.rs#L24-L44) | Declarations: pub(super) async fn platform( (L26); pub(super) fn cached_platform(cfg: &AiHubConfig) -> Option<PlatformInfo> { (L35); pub(super) async fn release_manifest( (L43); async fn release_index( (L51); pub(super) async fn fetch_cached( (L88); pub(super) async fn fetch(url: &str, transport: &Arc<dyn HttpTransport>) -> Result<Vec<u (L107); … 3 more |
| [`sdk/model-manager/src/source/ai_hub/mod.rs:L36-L56`](../../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/mod.rs#L36-L56) | Declarations: pub struct AiHubConfig { (L38); pub fn from_store(store: &crate::store::Store, chipset: String) -> Self { (L49); pub fn new( (L59); pub struct AiHubSource { (L76); pub fn new(display_name: String, model_name: String, cfg: AiHubConfig) -> Result<Self> { (L84); pub fn with_transport( (L94); … 6 more |
| [`sdk/model-manager/src/source/ai_hub/selector.rs:L11-L31`](../../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/selector.rs#L11-L31) | Declarations: fn runtime_rank(runtime: &str) -> usize { (L13); pub fn is_qairt_runtime(runtime: &str) -> bool { (L20); pub fn is_domain_supported(domain: &str) -> bool { (L26); fn find_chipset<'a>(plat: &'a PlatformInfo, chipset: &str) -> Option<&'a ChipsetInfo> { (L30); pub fn resolve_chipset(plat: &PlatformInfo, chipset: &str) -> Result<String> { (L43); pub fn resolve_chipset_display(plat: &PlatformInfo, chipset: &str) -> Option<String> { (L49); … 9 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
