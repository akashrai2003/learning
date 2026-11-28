# Model Manager Rust C Ffi

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 10

## Responsibility and boundaries

Rust-to-C functions translate handles, callbacks, strings, and typed requests across the native ABI. Audit error containment and memory ownership.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/src/ffi/chipset.rs:L10-L30`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/chipset.rs#L10-L30) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/src/ffi/chipset.rs:L10-L30`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/chipset.rs#L10-L30) | Declarations: pub struct GenieXChipsetInfo { (L12); pub struct GenieXChipsetList { (L19) |
| [`sdk/model-manager/src/ffi/hub_models.rs:L11-L31`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/hub_models.rs#L11-L31) | Declarations: pub struct GenieXHubModelInfo { (L13); pub struct GenieXHubModelList { (L21) |
| [`sdk/model-manager/src/ffi/init.rs:L17-L37`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/init.rs#L17-L37) | Declarations: pub(crate) fn get_store() -> Result<&'static Store, i32> { (L19); pub(crate) fn runtime_handle() -> Handle { (L24) |
| [`sdk/model-manager/src/ffi/logging.rs:L12-L32`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/logging.rs#L12-L32) | Declarations: pub enum GenieXLogLevel { (L14); fn geniex_model_log_emit(level: c_int, msg: *const c_char); (L23); pub fn log(level: GenieXLogLevel, msg: &str) { (L26); pub fn install_core_sink() { (L34); pub fn debug(msg: &str) { (L49); pub fn warn(msg: &str) { (L54); … 1 more |
| [`sdk/model-manager/src/ffi/mapping.rs:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/mapping.rs#L1-L19) | .rs file, 34 lines; inspect its callers and package contract. |
| [`sdk/model-manager/src/ffi/mod.rs:L1-L19`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/mod.rs#L1-L19) | .rs file, 24 lines; inspect its callers and package contract. |
| [`sdk/model-manager/src/ffi/pull.rs:L18-L38`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/pull.rs#L18-L38) | Declarations: pub enum GenieXHubSource { (L20); fn from(h: GenieXHubSource) -> Self { (L31); pub type GenieXDownloadProgressCb = (L44); pub struct GenieXModelPullInput { (L48); struct CCallback { (L103); fn progress_callback(cc: CCallback) -> ProgressCallback { (L111); … 1 more |
| [`sdk/model-manager/src/ffi/query.rs:L15-L35`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/query.rs#L15-L35) | Declarations: pub struct GenieXQuantCandidate { (L17); pub struct GenieXModelQueryOutput { (L24) |
| [`sdk/model-manager/src/ffi/store.rs:L13-L33`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/store.rs#L13-L33) | Declarations: pub enum GenieXModelType { (L15); pub(crate) fn to_ffi_type(t: ModelType) -> GenieXModelType { (L20); pub struct GenieXModelPaths { (L28); fn path_to_cptr(p: &Path) -> *mut c_char { (L38); fn detail_from_manifest(m: &ModelManifest) -> GenieXModelDetail { (L83); pub struct GenieXModelDetail { (L185); … 2 more |
| [`sdk/model-manager/src/ffi/types.rs:L16-L36`](../../../../OSS/GenieX/sdk/model-manager/src/ffi/types.rs#L16-L36) | Declarations: fn set_last_error(msg: &str) { (L18); fn clear_last_error() { (L23); pub struct GenieXFileProgress { (L56); pub fn err_to_code(e: &Error) -> i32 { (L62); pub fn report(e: &Error) -> i32 { (L90); pub fn report_msg(msg: &str, code: i32) -> i32 { (L94); … 9 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
