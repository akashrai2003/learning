# Model Manager Rust Tests

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 9

## Responsibility and boundaries

Model Manager Rust Tests groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/model-manager/tests/ai_hub_live.rs:L23-L43`](../../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_live.rs#L23-L43) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/model-manager/tests/ai_hub_live.rs:L23-L43`](../../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_live.rs#L23-L43) | Declarations: fn phi_source( (L25); async fn live_manifest_resolves_phi_model() { (L48); async fn live_phi_3_5_mini_e2e_pull() { (L64) |
| [`sdk/model-manager/tests/ai_hub_pull.rs:L15-L35`](../../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_pull.rs#L15-L35) | Declarations: fn release(server: &MockServer) -> String { (L17); fn rel_path(at: &str) -> String { (L21); async fn serve_release( (L26); fn config(server: &MockServer, chipset: &str, cache: &std::path::Path) -> AiHubConfig { (L54); async fn pull_testnet( (L64); async fn ai_hub_pull_writes_manifest_and_extracts_flat() { (L81); … 2 more |
| [`sdk/model-manager/tests/ai_hub_release_index.rs:L12-L32`](../../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_release_index.rs#L12-L32) | Declarations: fn release_manifest(version: &str, id: &str) -> String { (L14); async fn listed_ids(server: &MockServer) -> Vec<String> { (L29); async fn latest_hit_short_circuits_pinned_fetch() { (L43); async fn latest_miss_falls_back_to_pinned_version() { (L51); async fn env_override_skips_latest_directory() { (L59) |
| [`sdk/model-manager/tests/executor.rs:L23-L43`](../../../../OSS/GenieX/sdk/model-manager/tests/executor.rs#L23-L43) | Declarations: fn http_spec(name: &str, url: Url) -> FileSpec { (L25); fn deflate_spec(name: &str, url: Url, size: usize, offset: u64, compressed_len: usize) - (L33); fn config(files: usize, chunks: usize, interval_ms: u64) -> ExecutorConfig { (L46); fn recording_callback() -> (ProgressCallback, Arc<Mutex<Vec<Vec<FileProgress>>>>) { (L54); async fn mount_counted( (L65); async fn downloads_multi_file_multi_chunk_and_marks_progress() { (L86); … 9 more |
| [`sdk/model-manager/tests/hf_live.rs:L11-L31`](../../../../OSS/GenieX/sdk/model-manager/tests/hf_live.rs#L11-L31) | Declarations: async fn pull_hf(repo: &str, quant: Option<&str>) -> (Store, tempfile::TempDir) { (L13); fn assert_quant_file(store: &Store, repo: &str, quant: &str, file: &str) { (L32); async fn end_to_end_pull_via_hf() { (L50); async fn end_to_end_pull_qwen3_q4_0() { (L62); async fn end_to_end_pull_qwen2_fp16() { (L71); async fn end_to_end_pull_gpt_oss_20b_mxfp4() { (L80) |
| [`sdk/model-manager/tests/local_aihub_pull.rs:L18-L38`](../../../../OSS/GenieX/sdk/model-manager/tests/local_aihub_pull.rs#L18-L38) | Declarations: fn write_extracted(dir: &Path, supports_vision: bool) { (L20); async fn pull_local( (L28); fn extra_names(mf: &ModelManifest) -> Vec<&str> { (L45); async fn pull_from_extracted_dir_produces_qairt_manifest() { (L50); async fn pull_from_extracted_dir_supports_vision_yields_vlm() { (L86); async fn pull_from_local_zip_extracts_stored_and_deflate_entries() { (L94); … 1 more |
| [`sdk/model-manager/tests/modelscope_live.rs:L13-L33`](../../../../OSS/GenieX/sdk/model-manager/tests/modelscope_live.rs#L13-L33) | Declarations: async fn pull_ms(quant: Option<&str>) -> (Store, tempfile::TempDir) { (L15); async fn end_to_end_pull_via_modelscope() { (L35); async fn end_to_end_pull_qwen3_q8_0() { (L48) |
| [`sdk/model-manager/tests/proxy_smoke.rs:L17-L37`](../../../../OSS/GenieX/sdk/model-manager/tests/proxy_smoke.rs#L17-L37) | Declarations: async fn head_returns_size() { (L19); async fn get_range_writes_exact_bytes() { (L34); async fn get_range_continues_short_read_with_suffix_range() { (L56); async fn accept_range_request(listener: &TcpListener, expected_range: &str) -> TcpStream (L82); async fn get_range_retries_mid_stream_error_from_written_offset() { (L105); async fn get_range_stream_error_exhausts_retries() { (L141); … 3 more |
| [`sdk/model-manager/tests/pull_resume.rs:L21-L41`](../../../../OSS/GenieX/sdk/model-manager/tests/pull_resume.rs#L21-L41) | Declarations: async fn pull_resumes_after_mid_download_failure() { (L23) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
