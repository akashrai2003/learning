# JIT kernels: csrc/deep select

**Scope:** python/sglang/kernels/jit/csrc/deep_select · **Tracked files:** 22 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/deep_select/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/README.md#L1-L25) | .md | Headings: DeepSelect top-k; What is vendored; Build inputs; Re-syncing with upstream |
| [python/sglang/kernels/jit/csrc/deep_select/entry.cuh :L52-L76](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/entry.cuh#L52-L76) | .cuh | Native symbols: LaunchPlan, TopkNormal, TopkCluster, make_plan |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/.clang-format :L1-L4](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/.clang-format#L1-L4) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/README.md :L1-L20](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/README.md#L1-L20) | .md | Headings: Kerutils; Getting Started; Organization |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/common/common.h :L1-L15](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/common/common.h#L1-L15) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/common.h :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/common.h#L16-L40) | .h | Native symbols: class |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm100/intrinsics.cuh :L12-L36](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm100/intrinsics.cuh#L12-L36) | .cuh | Native symbols: CUTE_ALIGNAS, CLCResult, tcgen05_before_thread_sync, tcgen05_after_thread_sync, tmem_ld_32dp32bNx, tmem_ld_red_32dp32bNx, tmem_ld_16dp128bNx, tmem_ld_16dp256bNx |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm80/helpers.cuh :L33-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm80/helpers.cuh#L33-L55) | .cuh | Native symbols: st_shared |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm80/intrinsics.cuh :L10-L34](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm80/intrinsics.cuh#L10-L34) | .cuh | Native symbols: cp_async_cacheglobal, atomicadd_f32_with_policy_and_pred, trap |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm90/intrinsics.cuh :L41-L65](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/cuda/sm90/intrinsics.cuh#L41-L65) | .cuh | Native symbols: tma_bulk_reduce_add, barrier_cluster_arrive_release, barrier_cluster_arrive_relaxed, barrier_cluster_wait_acquire, mbarrier_arrive_relaxed_cluster, atomicadd_f32x4_with_poli… |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/device.cuh :L1-L11](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/device/device.cuh#L1-L11) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/host/host.h :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/host/host.h#L19-L43) | .h | Native symbols: KUException, KernelLaunchConfig, launch_kernel |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/kerutils.cuh :L1-L9](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/3rdparty/kerutils/include/kerutils/kerutils.cuh#L1-L9) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/LICENSE :L1-L21](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/LICENSE#L1-L21) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/bit_utils.cuh :L7-L31](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/bit_utils.cuh#L7-L31) | .cuh | Native symbols: bf16x2_to_u32, u32_to_bf16x2, distort, distort_x2, un_distort |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/common_parts.cuh :L44-L68](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/common_parts.cuh#L44-L68) | .cuh | Native symbols: EpilogueRunner, TopkSelectKernelBase, TmaParams, SharedMemoryPlanBase, EqGtPrefix, TopkSelectKernelBF16Base, CensusCounts, PivotAndQuota |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/config.h :L7-L29](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/config.h#L7-L29) | .h | Native symbols: TopkSelectConfig |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/utils.cuh :L6-L30](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/utils.cuh#L6-L30) | .cuh | Native symbols: warp_level_inclusive_prefix_sum, warp_level_exclusive_prefix_sum, warp_level_inclusive_suffix_sum, warp_level_exclusive_suffix_sum |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/v3/topk_select.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/v3/topk_select.cuh#L22-L46) | .cuh | Native symbols: TopkSelectKernelBF16Normal, SharedMemoryPlan, topk_kernel, topk_select_kernel_devfunc, run_topk_select_kernel |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/v3_cluster/topk_select.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/v3_cluster/topk_select.cuh#L29-L53) | .cuh | Native symbols: TopkSelectKernelBF16Cluster, RecvPair, StreamTail, StreamPlan, ClusterPivot, Quad, Reduced, at |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/v3_fp32/topk_select.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/cuda_kernels/v3_fp32/topk_select.cuh#L22-L46) | .cuh | Native symbols: TopkSelectKernelFP32, SharedMemoryPlanFP32, PivotAndQuota, topk_kernel, append_pair_at, run_topk_select_kernel |
| [python/sglang/kernels/jit/csrc/deep_select/vendor/structs.h :L12-L36](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deep_select/vendor/structs.h#L12-L36) | .h | Native symbols: TopkSelectArgs |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
