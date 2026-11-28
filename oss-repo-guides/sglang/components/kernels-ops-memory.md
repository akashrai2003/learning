# Kernel operation wrappers: memory

**Scope:** python/sglang/kernels/ops/memory · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/memory/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/memory/__init__.py#L1-L25) | .py | doc: Memory / KV-slot allocation kernels (Triton). |
| [python/sglang/kernels/ops/memory/adler32.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/memory/adler32.py#L20-L44) | .py | doc: Adler-32 checksum for GPU tensors. defines: _jit_adler32_module, _alloc_states, _reduce_states, adler32_strided_checksum |
| [python/sglang/kernels/ops/memory/allocator.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/memory/allocator.py#L10-L34) | .py | defines: batch_scan_width, get_and_clear_swa_pages_kernel, get_and_clear_swa_pages, alloc_extend_kernel, alloc_decode_kernel |
| [python/sglang/kernels/ops/memory/common.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/memory/common.py#L9-L33) | .py | defines: write_req_to_token_pool_triton, _get_last_loc_safe_kernel, get_last_loc_triton_safe, get_last_loc_kernel, get_last_loc_triton |
| [python/sglang/kernels/ops/memory/gpu_tensor_hash_blake3.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/ops/memory/gpu_tensor_hash_blake3.py#L25-L49) | .py | doc: Standard unkeyed BLAKE3-256 of a CUDA tensor's contiguous raw bytes. defines: _rotr, _g, _compress, _initial_cv, _reduce_cv, _load_word, _chunk_kernel, _parent_kernel … |
| [python/sglang/kernels/ops/memory/interleave_rows.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/memory/interleave_rows.py#L13-L37) | .py | doc: Coalesced row copies between interleaved CP rank and sequence order. defines: _interleave_rows_kernel, interleave_rows |
| [python/sglang/kernels/ops/memory/memcpy_triton.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/memory/memcpy_triton.py#L12-L36) | .py | doc: Offset/size-driven device memcpy kernel, migrated from defines: memcpy_triton_kernel, prod, memcpy_triton |
| [python/sglang/kernels/ops/memory/page_pack.py :L30-L54](../../../../OSS/sglang/python/sglang/kernels/ops/memory/page_pack.py#L30-L54) | .py | doc: Packing a unified-memory end band's live pages on the device. defines: _ranked_positions, pack_pairs_kernel, pack_pairs, remap_packed_pages_kernel, remap_packed_pages |
| [python/sglang/kernels/ops/memory/ptr_table.py :L10-L22](../../../../OSS/sglang/python/sglang/kernels/ops/memory/ptr_table.py#L10-L22) | .py | doc: Device-pointer tables for kernels that address several tensors per launch. defines: make_ptr_table |
| [python/sglang/kernels/ops/memory/row_compact.py :L11-L20](../../../../OSS/sglang/python/sglang/kernels/ops/memory/row_compact.py#L11-L20) | .py | defines: row_compact_bf16 |
| [python/sglang/kernels/ops/memory/small_copy.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/memory/small_copy.py#L10-L34) | .py | defines: _small_copy_kernel, try_small_copy, _write_host_ints_kernel, write_host_ints |
| [python/sglang/kernels/ops/memory/small_field_copy.py :L33-L57](../../../../OSS/sglang/python/sglang/kernels/ops/memory/small_field_copy.py#L33-L57) | .py | doc: One-launch copy of several small fields (JIT CUDA). defines: _jit_small_field_copy_module, _describe, SmallFieldCopyPlan, _run_host_desc |
| [python/sglang/kernels/ops/memory/virtual_slot.py :L32-L56](../../../../OSS/sglang/python/sglang/kernels/ops/memory/virtual_slot.py#L32-L56) | .py | doc: Virtual<->physical slot Triton kernels for the unified memory pool. defines: alloc_bind_inplace_kernel, alloc_bind_inplace, free_unbind_inplace_kernel, bind_inplace_kernel, free_unbind… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
