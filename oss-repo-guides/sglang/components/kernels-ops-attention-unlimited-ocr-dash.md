# Kernel operation wrappers: attention/unlimited ocr dash

**Scope:** python/sglang/kernels/ops/attention/unlimited_ocr_dash · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/__init__.py#L1-L1) | .py | doc: Unlimited-OCR v2 DASH block-sparse attention kernels. |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/attend.py :L37-L61](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/attend.py#L37-L61) | .py | doc: Bias-aware block-sparse GQA attention for DASH (Triton). defines: _max_topk_chunks, _decode_partials, _dash_sparse_fwd_kernel, _dash_sparse_decode_kernel, dash_sparse_attn, _bias_opera… |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/common.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/common.py#L27-L51) | .py | doc: Shared DASH attention constants and split-K merge kernel. defines: _merge_topk_attn_out_kernel |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/dash.metal :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/dash.metal#L1-L25) | .metal | .metal file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/decode_meta.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/decode_meta.py#L19-L43) | .py | doc: Fused one-token decode metadata for page isolation and Page2D RoPE. defines: _decode_meta_kernel, _decode_allow_kernel, _cos_sin_2d_kernel, _local_union_kernel, _rows_or_new, dash_deco… |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/dispatch.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/dispatch.py#L26-L50) | .py | doc: Device dispatch wrappers for Unlimited-OCR v2 DASH operators. defines: dash_sparse_attn, dash_sparse_attn_decode, win_bounds_decode, route_prefill, kbar_refresh_tail, route_decode, das… |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/metal.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/metal.py#L29-L53) | .py | doc: Metal kernels for the DASH attention path on Apple MPS. defines: _metal_src, _attend_lib, _route_lib, _kbar_lib, _rope_lib, _decode_meta_lib, compile_kernels, _row_major … |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/mps.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/mps.py#L27-L51) | .py | doc: DASH routing and sparse attend for Apple MPS. defines: _flush, _summary_keys, kbar_refresh, kbar_refresh_torch, _decode_rows, win_bounds_decode, _block_scores, _remote_keep … |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/page2d_rope.py :L8-L32](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/page2d_rope.py#L8-L32) | .py | doc: Page2D NeoX RoPE application kernels (Triton, bf16 bit-exact with PyTorch). defines: _rope2d_torch, _get_rope_kernel, apply_page2d_rope, _get_rope_kernel_pair, _rope_pair_ok, apply_pag… |
| [python/sglang/kernels/ops/attention/unlimited_ocr_dash/route.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/unlimited_ocr_dash/route.py#L24-L48) | .py | doc: Fused Triton DASH routing: page summaries, remote block scores, and defines: _want_tiled, _kbar_page_kernel, _score_kernel, _entmax_kernel, _score_tiled_kernel, _tile_load, _entmax_til… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
