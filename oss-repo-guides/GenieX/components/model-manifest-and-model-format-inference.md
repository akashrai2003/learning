# Model Manifest And Model Format Inference

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 3

## Responsibility and boundaries

Model Manifest And Model Format Inference groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/src/manifest/gguf.rs:L34-L54`](../../../../OSS/GenieX/sdk/model-manager/src/manifest/gguf.rs#L34-L54) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/src/manifest/gguf.rs:L34-L54`](../../../../OSS/GenieX/sdk/model-manager/src/manifest/gguf.rs#L34-L54) | Declarations: pub(crate) async fn probe_quant( (L36); pub(crate) fn quant_from_file(path: &Path) -> Option<String> { (L60); enum Scan { (L74); fn scan(buf: &[u8]) -> Scan { (L80); fn walk_kv(buf: &[u8]) -> Option<Scan> { (L84); struct Reader<'a> { (L115); … 13 more |
| [`sdk/model-manager/src/manifest/infer.rs:L12-L32`](../../../../OSS/GenieX/sdk/model-manager/src/manifest/infer.rs#L12-L32) | Declarations: pub struct ManifestHint { (L14); pub fn quant_sort_key(quant: &str) -> (usize, &str) { (L28); pub fn infer_manifest_from_names( (L36); pub(crate) fn infer_model_type(hint: &ManifestHint, file_names: &[String]) -> ModelType  (L170); struct ConfigJson { (L186); fn classify_from_config(bytes: &[u8]) -> Option<ModelType> { (L215); … 29 more |
| [`sdk/model-manager/src/manifest/mod.rs:L9-L29`](../../../../OSS/GenieX/sdk/model-manager/src/manifest/mod.rs#L9-L29) | Declarations: pub enum ModelType { (L11); pub struct ModelFileInfo { (L19); fn null_as_default<'de, T, D>(deserializer: D) -> Result<T, D::Error> (L30); pub struct ModelManifest { (L40); pub fn downloaded_files(&self) -> impl Iterator<Item = &ModelFileInfo> { (L71); pub fn total_size(&self) -> i64 { (L79); … 1 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
