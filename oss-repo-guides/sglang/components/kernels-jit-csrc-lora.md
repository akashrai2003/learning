# JIT kernels: csrc/lora

**Scope:** python/sglang/kernels/jit/csrc/lora · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/lora/moe_lora_align_kernel.cu :L59-L83](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/lora/moe_lora_align_kernel.cu#L59-L83) | .cu | Native symbols: MoeLoraAlignBlockSizeKernel, moe_lora_align_block_size_kernel, lora_count_and_sort_expert_tokens_kernel, moe_lora_align_block_size_small_batch_expert_kernel |
| [python/sglang/kernels/jit/csrc/lora/trtllm_lora_temp/moe_lora_merged_align_kernel.cu :L52-L76](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/lora/trtllm_lora_temp/moe_lora_merged_align_kernel.cu#L52-L76) | .cu | Native symbols: MoeLoraMergedAlignKernel, adapter_is_enabled, compute_virtual_id, count_and_sort_expert_tokens_kernel, moe_align_block_size_kernel, fused_align_scatter_kernel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
