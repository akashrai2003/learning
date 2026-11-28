# AOT kernels: csrc/infllm v2

**Scope:** python/sglang/kernels/aot/csrc/infllm_v2 · **Tracked files:** 22 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/flash_api.cpp :L22-L46](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/flash_api.cpp#L22-L46) | .cpp | Native symbols: set_params_fprop, run_mha_fwd_split_stage1, set_params_alibi |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/block_info.h :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/block_info.h#L12-L36) | .h | Native symbols: BlockInfo |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/dropout.h :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/dropout.h#L11-L35) | .h | Native symbols: Dropout |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash.h :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash.h#L17-L41) | .h | Native symbols: Qkv_params, Flash_fwd_params, run_mha_fwd_splitkv_dispatch |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_blockmask.h :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_blockmask.h#L4-L28) | .h | Native symbols: fwdIterator, max_no_larger |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_kernel.h :L59-L83](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_kernel.h#L59-L83) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_launch_template.h :L28-L52](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_launch_template.h#L28-L52) | .h | Native symbols: kernelName, run_flash_fwd, run_flash_splitkv_fwd, run_flash_splitkv_fwd_stage1, run_mha_fwd_splitkv_dispatch |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim128_bf16_causal_sm80.cu :L1-L8](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim128_bf16_causal_sm80.cu#L1-L8) | .cu | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim128_bf16_sm80.cu :L1-L8](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim128_bf16_sm80.cu#L1-L8) | .cu | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim64_bf16_causal_sm80.cu :L1-L8](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim64_bf16_causal_sm80.cu#L1-L8) | .cu | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim64_bf16_sm80.cu :L1-L8](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/flash_fwd_split_hdim64_bf16_sm80.cu#L1-L8) | .cu | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/hardware_info.h :L23-L39](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/hardware_info.h#L23-L39) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/kernel_traits.h :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/kernel_traits.h#L16-L40) | .h | Native symbols: Flash_kernel_traits, Flash_fwd_kernel_traits |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/mask.h :L130-L154](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/mask.h#L130-L154) | .h | Native symbols: Mask |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/philox.cuh :L7-L31](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/philox.cuh#L7-L31) | .cuh | Native symbols: ull2 |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/philox_unpack.cuh :L1-L4](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/philox_unpack.cuh#L1-L4) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/rotary.h :L20-L44](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/rotary.h#L20-L44) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/softmax.h :L22-L46](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/softmax.h#L22-L46) | .h | Native symbols: Softmax, thread_reduce_, quad_allreduce_, reduce_, reduce_max, reduce_sum |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/static_switch.h :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/static_switch.h#L1-L25) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/utils.h :L93-L117](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_attn/src/utils.h#L93-L117) | .h | Native symbols: MaxOp, SumOp, Allreduce, operator |
| [python/sglang/kernels/aot/csrc/infllm_v2/flash_extension.cc :L31-L55](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/flash_extension.cc#L31-L55) | .cc | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/infllm_v2/max_pooling.cu :L27-L51](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/infllm_v2/max_pooling.cu#L27-L51) | .cu | Native symbols: max_pooling_1d_varlen_kernel, infllm_v2_max_pooling_1d_varlen |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
