# Rust workspace: sglang-mm

**Scope:** rust/sglang-mm · **Tracked files:** 23 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 23 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/sglang-mm/Cargo.toml :L1-L25](../../../../OSS/sglang/rust/sglang-mm/Cargo.toml#L1-L25) | .toml | Config sections/keys: package, package.metadata.sglang, lib, features, dependencies |
| [rust/sglang-mm/README.md :L1-L25](../../../../OSS/sglang/rust/sglang-mm/README.md#L1-L25) | .md | Headings: sglang-mm; Architecture; Server pipeline architecture; Python API; Common (model-agnostic) |
| [rust/sglang-mm/bench/bench_parity.py :L20-L44](../../../../OSS/sglang/rust/sglang-mm/bench/bench_parity.py#L20-L44) | .py | defines: ref_patchify, rs_patchify, rs_decode_patchify, make_photo_like, encode, parity_a, parity_b, bench |
| [rust/sglang-mm/pyproject.toml :L1-L12](../../../../OSS/sglang/rust/sglang-mm/pyproject.toml#L1-L12) | .toml | Config sections/keys: build-system, project, tool.maturin |
| [rust/sglang-mm/src/common/fetch.rs :L25-L49](../../../../OSS/sglang/rust/sglang-mm/src/common/fetch.rs#L25-L49) | .rs | Rust declarations: ByteBudget, new, claim, remaining, charge_existing, release, fetch_bytes, fetch_local_file_budgeted, fetch_bytes_budgeted, decode_base64_budgeted |
| [rust/sglang-mm/src/common/mod.rs :L1-L25](../../../../OSS/sglang/rust/sglang-mm/src/common/mod.rs#L1-L25) | .rs | Rust declarations: fetch, par, resize, token_layout, transforms, pool, pool_threads_override, content_hash_u64, decode_rgb, decode_rescale |
| [rust/sglang-mm/src/common/par.rs :L30-L54](../../../../OSS/sglang/rust/sglang-mm/src/common/par.rs#L30-L54) | .rs | Rust declarations: try_map, try_map, for_chunks_mut, for_chunks_mut, in_pool, in_pool |
| [rust/sglang-mm/src/common/resize.rs :L8-L32](../../../../OSS/sglang/rust/sglang-mm/src/common/resize.rs#L8-L32) | .rs | Rust declarations: Filter, Resample, filter, precision, support, eval, sinc, lanczos, bicubic, Coeffs |
| [rust/sglang-mm/src/common/token_layout.rs :L13-L37](../../../../OSS/sglang/rust/sglang-mm/src/common/token_layout.rs#L13-L37) | .rs | Rust declarations: ExpandedPrompt, apply_layout, layout_by_placeholder, tests, expand, expands_in_order_with_inclusive_offsets, count_mismatch_errs, zero_count_errs, no_placeholders_no_item… |
| [rust/sglang-mm/src/common/transforms.rs :L13-L37](../../../../OSS/sglang/rust/sglang-mm/src/common/transforms.rs#L13-L37) | .rs | Rust declarations: normalize_rgb_f32, pad_to_grid, extract_patches_hwc, patch_grid |
| [rust/sglang-mm/src/driver.rs :L20-L44](../../../../OSS/sglang/rust/sglang-mm/src/driver.rs#L20-L44) | .rs | Rust declarations: ImageSource, MmInput, OutputItem, Output, resolve, add_media_bytes, process, tests, png, processes_typed_image_request |
| [rust/sglang-mm/src/dsv41/mod.rs :L4-L28](../../../../OSS/sglang/rust/sglang-mm/src/dsv41/mod.rs#L4-L28) | .rs | Rust declarations: ImagePlan, resize_patchify, python, resize_patchify, register |
| [rust/sglang-mm/src/inkling/mod.rs :L21-L45](../../../../OSS/sglang/rust/sglang-mm/src/inkling/mod.rs#L21-L45) | .rs | Rust declarations: pad_bits, luts, grid, patchify_into, patchify_alloc, InklingProcessor, name, preprocess_batch, python, Patches |
| [rust/sglang-mm/src/lib.rs :L8-L28](../../../../OSS/sglang/rust/sglang-mm/src/lib.rs#L8-L28) | .rs | Rust declarations: common, driver, dsv41, inkling, pipeline, qwen_vl, registry, _multimodal |
| [rust/sglang-mm/src/pipeline.rs :L13-L37](../../../../OSS/sglang/rust/sglang-mm/src/pipeline.rs#L13-L37) | .rs | Rust declarations: TensorData, len, is_empty, Tensor, NamedTensors, DecodedMedia, Geometry, ProcessedItem, TokenPattern, Segment |
| [rust/sglang-mm/src/qwen_vl/mod.rs :L19-L43](../../../../OSS/sglang/rust/sglang-mm/src/qwen_vl/mod.rs#L19-L43) | .rs | Rust declarations: MropeItem, QwenVlSpec, Resampler, from, QwenVlProcessor, normalize_lut, new, from_spec_json, factor, patchify |
| [rust/sglang-mm/src/registry.rs :L13-L37](../../../../OSS/sglang/rust/sglang-mm/src/registry.rs#L13-L37) | .rs | Rust declarations: PreprocessedImage, ImageProcessorSpec, name, preprocess_batch, ProcessorRegistry, default, new, register, lookup, list_names |
| [rust/sglang-mm/tests/generate_golden.py :L1-L25](../../../../OSS/sglang/rust/sglang-mm/tests/generate_golden.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [rust/sglang-mm/tests/rlib_is_single_threaded.rs :L18-L42](../../../../OSS/sglang/rust/sglang-mm/tests/rlib_is_single_threaded.rs#L18-L42) | .rs | Rust declarations: thread_names, png, processing_a_request_spawns_no_worker_threads |
| [rust/sglang-mm/tests/test_golden.py :L16-L40](../../../../OSS/sglang/rust/sglang-mm/tests/test_golden.py#L16-L40) | .py | defines: bf16_bits_to_f32, test_patchify_rgb_bit_exact, test_decode_patchify_png_bit_exact, test_batch_matches_single, test_golden_fixtures_exist |
| [rust/sglang-mm/tests/test_hash_fetch.py :L26-L50](../../../../OSS/sglang/rust/sglang-mm/tests/test_hash_fetch.py#L26-L50) | .py | defines: png_bytes, wav_bytes, make_proc |
| [rust/sglang-mm/tests/test_integration.py :L18-L42](../../../../OSS/sglang/rust/sglang-mm/tests/test_integration.py#L18-L42) | .py | defines: encode, run, compare |
| [rust/sglang-mm/tests/test_resize_parity.py :L13-L37](../../../../OSS/sglang/rust/sglang-mm/tests/test_resize_parity.py#L13-L37) | .py | defines: py_scaled_dims, pil_resize, tv_resize, rs_resize, test_resize_bit_exact, test_resize_bit_exact_random_sweep, test_unknown_resample_rejected, test_scaled_dims_sweep … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
