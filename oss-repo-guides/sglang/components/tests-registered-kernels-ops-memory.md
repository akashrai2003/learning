# Registered tests: kernels/ops/memory

**Scope:** test/registered/kernels/ops/memory · **Tracked files:** 10 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/memory/test_adler32_checksum.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_adler32_checksum.py#L15-L39) | .py | doc: Tests for Adler-32 GPU checksum against Python zlib.adler32. defines: _ref_adler32, _ref_strided_adler32, TestAdler32 |
| [test/registered/kernels/ops/memory/test_blake3.py :L57-L81](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_blake3.py#L57-L81) | .py | doc: Standard BLAKE3 answers, incomplete trees, and tensor byte semantics. defines: TestBLAKE3 |
| [test/registered/kernels/ops/memory/test_gpu_tensor_blake3.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_gpu_tensor_blake3.py#L31-L55) | .py | doc: BLAKE3 reference vectors, structured collision regressions and stream use. defines: _reference, TestGpuTensorBlake3 |
| [test/registered/kernels/ops/memory/test_interleave_rows.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_interleave_rows.py#L18-L42) | .py | doc: interleave_rows must match the torch reshape/transpose reference of the defines: _to_sequence_ref, _to_rank_major_ref, _padded_rows, test_round_trip_matches_reference, test_offsets_pas… |
| [test/registered/kernels/ops/memory/test_paged_allocator.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_paged_allocator.py#L18-L42) | .py | defines: TestPagedAllocator |
| [test/registered/kernels/ops/memory/test_row_compact.py :L19-L39](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_row_compact.py#L19-L39) | .py | doc: The vectorized row-scale kernel must be BIT-identical to the triton defines: test_row_compact_bitexact |
| [test/registered/kernels/ops/memory/test_small_copy.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_small_copy.py#L31-L55) | .py | defines: _as_bytes, TestSmallCopy, _raw_bits, TestSmallFieldCopy |
| [test/registered/kernels/ops/memory/test_swa_page_free.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_swa_page_free.py#L15-L39) | .py | defines: TestSwaPageFree |
| [test/registered/kernels/ops/memory/test_translate_token_ids_strided.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_translate_token_ids_strided.py#L36-L60) | .py | doc: ``translate_token_ids`` must walk `loc` and `out` by their own strides. defines: TestTranslateTokenIdsStrided |
| [test/registered/kernels/ops/memory/test_virtual_slot_binding.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/ops/memory/test_virtual_slot_binding.py#L20-L44) | .py | doc: Free-list prefix views must not compile new bind kernels after odd consumes. defines: TestVirtualSlotBinding |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
