# Model Manager Transfer Executor

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 3

## Responsibility and boundaries

The Rust executor downloads artifacts in chunks, reports progress, resumes interrupted work, and owns cancellation and retry behavior.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/src/executor/chunk.rs:L17-L37`](../../../../OSS/GenieX/sdk/model-manager/src/executor/chunk.rs#L17-L37) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/src/executor/chunk.rs:L17-L37`](../../../../OSS/GenieX/sdk/model-manager/src/executor/chunk.rs#L17-L37) | Declarations: pub struct ChunkRange { (L19); pub struct ChunkPlan { (L26); pub fn plan_chunks(file_size: u64) -> ChunkPlan { (L32); pub(crate) fn single_chunk_plan(file_size: u64) -> ChunkPlan { (L37); pub(crate) fn plan_chunks_with_floor(file_size: u64, min_chunk_size: u64) -> ChunkPlan { (L48); fn effective_min_chunk_size() -> u64 { (L71); … 11 more |
| [`sdk/model-manager/src/executor/mod.rs:L28-L48`](../../../../OSS/GenieX/sdk/model-manager/src/executor/mod.rs#L28-L48) | Declarations: pub struct FileProgress { (L30); pub type ProgressCallback = Box<dyn Fn(&[FileProgress]) -> bool + Send + Sync>; (L37); pub struct ExecutorConfig { (L40); pub fn resolve(default_file_concurrency: usize) -> Self { (L47); struct StopSignals { (L60); fn new() -> Self { (L66); … 26 more |
| [`sdk/model-manager/src/executor/resume.rs:L11-L31`](../../../../OSS/GenieX/sdk/model-manager/src/executor/resume.rs#L11-L31) | Declarations: pub(crate) fn marker_path(dest_dir: &Path, name: &str) -> PathBuf { (L13); pub(crate) fn filter_pending(files: &[FileSpec], dest_dir: &Path) -> Vec<FileSpec> { (L17); fn needs_fetch(spec: &FileSpec, dest_dir: &Path) -> bool { (L25); fn filter_pending_cases() { (L47); type Bytes<'a> = Option<&'a [u8]>; (L56) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
