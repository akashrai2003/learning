# Component 088: torch / xpu

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 8 · **Common types:** `.py` 8

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `torch/xpu`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python frontend and subsystem flow:** Begin with the exported Python API or package initializer, then follow imports into the subsystem implementation and down to ATen/c10 or `torch._C` only where the behavior crosses native boundaries. Track state ownership, validation/errors, serialization and compatibility separately from compute. Read subsystem tests and public docs alongside implementation; module-local helpers are not automatically public API.

**Scope-specific walk:** The XPU Python package exposes device/runtime utilities and tracing. Trace user API through native binding/runtime and device guard into ATen XPU kernels; validate initialization, streams, memory and error behavior with XPU-specific tests and component 013/025/095.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [080](../components/080-torch-export-functorch-higher-order-ops-lazy-more.md), [081](../components/081-torch-numpy-prims-prims-common-refs-more.md), [082](../components/082-torch-ao-autograd-backends-compiler-more.md), [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [084](../components/084-torch-distributions-export-fft-foreach-more.md), [085](../components/085-torch-masked-monitor-mps-mtia-more.md), [086](../components/086-torch-onnx-optim-package-profiler-more.md), [087](../components/087-torch-testing-utils.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/xpu/_utils.py` — class XPUCodename](<../../../../OSS/pytorch/torch/xpu/_utils.py#L12>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/xpu/_utils.py#L12)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`torch/xpu/__init__.py`](../../../../OSS/pytorch/torch/xpu/__init__.py) | Python module; top-level: _initialized, _tls, _initialization_lock, _queued_calls, _is_in_bad_fork, _lazy_seed_tracker, default_generators; This package introduces support for the XPU backend, specifically tail… |
| [`torch/xpu/_gpu_trace.py`](../../../../OSS/pytorch/torch/xpu/_gpu_trace.py) | Python module; top-level: EventCreationCallbacks, EventDeletionCallbacks, EventRecordCallbacks, EventWaitCallbacks, MemoryAllocationCallbacks, MemoryDeallocationCallbacks, StreamCreationCallbacks |
| [`torch/xpu/_pin_memory_utils.py`](../../../../OSS/pytorch/torch/xpu/_pin_memory_utils.py) | Python module; top-level: pin_memory, unpin_memory |
| [`torch/xpu/_utils.py`](../../../../OSS/pytorch/torch/xpu/_utils.py) | Python module; top-level: XPUCodename, XPUArch, _DEVICE_ID_TO_CODENAME, _CODENAME_TO_ARCH, get_xpu_codename, get_xpu_arch, _get_device_index |
| [`torch/xpu/graphs.py`](../../../../OSS/pytorch/torch/xpu/graphs.py) | Python module; top-level: __all__, _R, _P, is_current_stream_capturing, graph_pool_handle, XPUGraph, graph |
| [`torch/xpu/memory.py`](../../../../OSS/pytorch/torch/xpu/memory.py) | Python module; top-level: empty_cache, reset_peak_memory_stats, reset_accumulated_memory_stats, memory_stats_as_nested_dict, _recurse_add_to_result, memory_stats, memory_allocated |
| [`torch/xpu/random.py`](../../../../OSS/pytorch/torch/xpu/random.py) | Python module; top-level: get_rng_state, get_rng_state_all, set_rng_state, set_rng_state_all, manual_seed, manual_seed_all, seed |
| [`torch/xpu/streams.py`](../../../../OSS/pytorch/torch/xpu/streams.py) | Python module; top-level: Stream, Event |

</details>
