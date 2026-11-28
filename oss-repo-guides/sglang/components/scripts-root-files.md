# scripts: root files

**Scope:** scripts · **Tracked files:** 17 · **Revision:** 0d311f2508d8

Build, CI, release and repository maintenance workflows encode project assumptions. Trace inputs, environment and generated outputs before changing them.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 17 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [scripts/build_sgl_deep_gemm.sh :L1-L25](../../../../OSS/sglang/scripts/build_sgl_deep_gemm.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/build_sgl_deepep.sh :L1-L25](../../../../OSS/sglang/scripts/build_sgl_deepep.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/build_sgl_deepep_v25.sh :L1-L25](../../../../OSS/sglang/scripts/build_sgl_deepep_v25.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/build_sgl_flash_mla.sh :L1-L25](../../../../OSS/sglang/scripts/build_sgl_flash_mla.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/convert_otel_2_perfetto.py :L44-L68](../../../../OSS/sglang/scripts/convert_otel_2_perfetto.py#L44-L68) | .py | defines: id_generator, SpanLayoutContainer, new_metadata_level1, new_metadata_level2, __find_line, load_otel_data, extract_all_otel_spans, build_otel_span_tree … |
| [scripts/install_efa.sh :L1-L25](../../../../OSS/sglang/scripts/install_efa.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/killall_sglang.sh :L1-L25](../../../../OSS/sglang/scripts/killall_sglang.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/rename_sgl_deep_gemm_whl.sh :L1-L25](../../../../OSS/sglang/scripts/rename_sgl_deep_gemm_whl.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/rename_sgl_fa3_whl.sh :L1-L25](../../../../OSS/sglang/scripts/rename_sgl_fa3_whl.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/rename_sgl_flash_mla_whl.sh :L1-L25](../../../../OSS/sglang/scripts/rename_sgl_flash_mla_whl.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [scripts/update_deepep_whl_index.py :L13-L37](../../../../OSS/sglang/scripts/update_deepep_whl_index.py#L13-L37) | .py | doc: Update the PEP 503 indexes for sgl-deep-ep and sgl-deep-ep-v25 release wheels. defines: _sha256, _wheel_pattern, _ensure_root_link, update_wheel_index, main |
| [scripts/update_deepgemm_whl_index.py :L14-L38](../../../../OSS/sglang/scripts/update_deepgemm_whl_index.py#L14-L38) | .py | defines: update_wheel_index, main |
| [scripts/update_fa3_whl_index.py :L13-L37](../../../../OSS/sglang/scripts/update_fa3_whl_index.py#L13-L37) | .py | defines: update_wheel_index, main |
| [scripts/update_flashmla_whl_index.py :L13-L37](../../../../OSS/sglang/scripts/update_flashmla_whl_index.py#L13-L37) | .py | defines: update_wheel_index, main |
| [scripts/update_kernel_whl_index.py :L17-L41](../../../../OSS/sglang/scripts/update_kernel_whl_index.py#L17-L41) | .py | defines: check_wheel_cuda_version, update_wheel_index, _update_non_cuda_wheel_index, update_wheel_index_xpu, update_wheel_index_rocm, update_wheel_index_musa, main |
| [scripts/update_nightly_whl_index.py :L19-L43](../../../../OSS/sglang/scripts/update_nightly_whl_index.py#L19-L43) | .py | doc: Update the wheel index for nightly SGLang releases. defines: compute_sha256, update_wheel_index, main |
| [scripts/update_pr_whl_index.py :L17-L41](../../../../OSS/sglang/scripts/update_pr_whl_index.py#L17-L41) | .py | doc: Update the wheel index for PR SGLang releases. defines: compute_sha256, update_wheel_index, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
