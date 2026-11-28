# Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 226 · **Common types:** `.py` 178, `.pyi` 32, `.h` 5, `.in` 4, `.txt` 2, `.md` 2, `.bzl` 1, `.json` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `torch`, `torch/_C`, `torch/_C/_acc`, `torch/_C/_dynamo`, `torch/_C/_export`, `torch/_C_flatbuffer`, `torch/_awaits`, `torch/_custom_op`, `torch/_decomp`, `torch/_dispatch`, `torch/_dynamo`, `torch/_dynamo/backends`, `torch/_dynamo/polyfills`, `torch/_dynamo/repro`, `torch/_dynamo/variables`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python frontend and subsystem flow:** Begin with the exported Python API or package initializer, then follow imports into the subsystem implementation and down to ATen/c10 or `torch._C` only where the behavior crosses native boundaries. Track state ownership, validation/errors, serialization and compatibility separately from compute. Read subsystem tests and public docs alongside implementation; module-local helpers are not automatically public API.

**Scope-specific walk:** This group includes root package/build metadata, generated typing templates and Python/native dispatcher/compiler frontends. Read `torch/__init__.py` and `.pyi.in` sources as public boundary; follow API exports to `torch._C`, generated bindings or Python implementations, and verify behavior in the matching tests. Never edit generated `.pyi` output in place.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [080](../components/080-torch-export-functorch-higher-order-ops-lazy-more.md), [081](../components/081-torch-numpy-prims-prims-common-refs-more.md), [082](../components/082-torch-ao-autograd-backends-compiler-more.md), [084](../components/084-torch-distributions-export-fft-foreach-more.md), [085](../components/085-torch-masked-monitor-mps-mtia-more.md), [086](../components/086-torch-onnx-optim-package-profiler-more.md), [087](../components/087-torch-testing-utils.md), [088](../components/088-torch-xpu.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 1](../README.md#phase-1). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/_VF.py` — class VFModule](<../../../../OSS/pytorch/torch/_VF.py#L20>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_VF.py#L20)
- [`torch/_dynamo/test_case.py` — run_tests](<../../../../OSS/pytorch/torch/_dynamo/test_case.py#L101>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/test_case.py#L101)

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
| [`torch/CMakeLists.txt`](../../../../OSS/pytorch/torch/CMakeLists.txt) | Documentation: This file used to build libtorch.so.; Now it only builds the Torch python bindings.; Generate files; NB: This has to match the condition under which the JIT test directory; opening: if(NOT CAFFE2… |
| [`torch/REVIEW.md`](../../../../OSS/pytorch/torch/REVIEW.md) | Documentation: `torch/` review guide; weights_only allowlist; Where to allowlist; Checks for every new entry; opening: Skip this section unless the PR adds a global through `torch.serialization.add_safe_globals… |
| [`torch/_C/_VariableFunctions.pyi.in`](../../../../OSS/pytorch/torch/_C/_VariableFunctions.pyi.in) | .in text/data; first record: from collections.abc import Callable, Sequence |
| [`torch/_C/__init__.pyi.in`](../../../../OSS/pytorch/torch/_C/__init__.pyi.in) | .in text/data; first record: from collections.abc import Callable, Iterable, Iterator, Sequence |
| [`torch/_C/_acc/__init__.pyi`](../../../../OSS/pytorch/torch/_C/_acc/__init__.pyi) | .pyi text/data; first record: from torch import Tensor |
| [`torch/_C/_aoti.pyi`](../../../../OSS/pytorch/torch/_C/_aoti.pyi) | .pyi text/data; first record: from ctypes import c_void_p |
| [`torch/_C/_autograd.pyi`](../../../../OSS/pytorch/torch/_C/_autograd.pyi) | .pyi text/data; first record: from collections.abc import Callable |
| [`torch/_C/_cpu.pyi`](../../../../OSS/pytorch/torch/_C/_cpu.pyi) | .pyi text/data; first record: from typing import Any |
| [`torch/_C/_cudnn.pyi`](../../../../OSS/pytorch/torch/_C/_cudnn.pyi) | .pyi text/data; first record: from enum import IntEnum |
| [`torch/_C/_cusparselt.pyi`](../../../../OSS/pytorch/torch/_C/_cusparselt.pyi) | .pyi text/data; first record: def getVersionInt() -&gt; int: ... |
| [`torch/_C/_distributed.pyi`](../../../../OSS/pytorch/torch/_C/_distributed.pyi) | .pyi text/data; first record: class Placement: |
| [`torch/_C/_distributed_autograd.pyi`](../../../../OSS/pytorch/torch/_C/_distributed_autograd.pyi) | .pyi text/data; first record: from typing import Any |
| [`torch/_C/_distributed_c10d.pyi`](../../../../OSS/pytorch/torch/_C/_distributed_c10d.pyi) | .pyi text/data; first record: from collections.abc import Callable |
| [`torch/_C/_distributed_rpc.pyi`](../../../../OSS/pytorch/torch/_C/_distributed_rpc.pyi) | .pyi text/data; first record: from datetime import timedelta |
| [`torch/_C/_distributed_rpc_testing.pyi`](../../../../OSS/pytorch/torch/_C/_distributed_rpc_testing.pyi) | .pyi text/data; first record: import torch |
| [`torch/_C/_dynamo/__init__.pyi`](../../../../OSS/pytorch/torch/_C/_dynamo/__init__.pyi) | .pyi text/data; first record: from . import compiled_autograd, eval_frame, guards # noqa: F401 |
| [`torch/_C/_dynamo/compiled_autograd.pyi`](../../../../OSS/pytorch/torch/_C/_dynamo/compiled_autograd.pyi) | .pyi text/data; first record: from collections.abc import Callable |
| [`torch/_C/_dynamo/eval_frame.pyi`](../../../../OSS/pytorch/torch/_C/_dynamo/eval_frame.pyi) | .pyi text/data; first record: import enum |
| [`torch/_C/_dynamo/guards.pyi`](../../../../OSS/pytorch/torch/_C/_dynamo/guards.pyi) | .pyi text/data; first record: import enum |
| [`torch/_C/_dynamo/utils.pyi`](../../../../OSS/pytorch/torch/_C/_dynamo/utils.pyi) | .pyi text/data; first record: from torch import device, Stream |
| [`torch/_C/_export/__init__.pyi`](../../../../OSS/pytorch/torch/_C/_export/__init__.pyi) | .pyi text/data; first record: class CppExportedProgram: ... |
| [`torch/_C/_export/pt2_archive_constants.pyi`](../../../../OSS/pytorch/torch/_C/_export/pt2_archive_constants.pyi) | .pyi text/data; first record: ARCHIVE_ROOT_NAME: str = ... |
| [`torch/_C/_functionalization.pyi`](../../../../OSS/pytorch/torch/_C/_functionalization.pyi) | .pyi text/data; first record: from torch import Tensor |
| [`torch/_C/_functions.pyi`](../../../../OSS/pytorch/torch/_C/_functions.pyi) | .pyi text/data; first record: from typing import AnyStr, overload |
| [`torch/_C/_functorch.pyi`](../../../../OSS/pytorch/torch/_C/_functorch.pyi) | .pyi text/data; first record: from enum import Enum |
| [`torch/_C/_instruction_counter.pyi`](../../../../OSS/pytorch/torch/_C/_instruction_counter.pyi) | .pyi text/data; first record: def start() -&gt; int: ... |
| [`torch/_C/_itt.pyi`](../../../../OSS/pytorch/torch/_C/_itt.pyi) | .pyi text/data; first record: def is_available() -&gt; None: ... |
| [`torch/_C/_jit_tree_views.pyi`](../../../../OSS/pytorch/torch/_C/_jit_tree_views.pyi) | .pyi text/data; first record: from typing import Any |
| [`torch/_C/_lazy.pyi`](../../../../OSS/pytorch/torch/_C/_lazy.pyi) | .pyi text/data; first record: from torch import Tensor |
| [`torch/_C/_lazy_ts_backend.pyi`](../../../../OSS/pytorch/torch/_C/_lazy_ts_backend.pyi) | .pyi text/data; first record: from typing import Any |
| [`torch/_C/_monitor.pyi`](../../../../OSS/pytorch/torch/_C/_monitor.pyi) | .pyi text/data; first record: import datetime |
| [`torch/_C/_nn.pyi.in`](../../../../OSS/pytorch/torch/_C/_nn.pyi.in) | .in text/data; first record: from collections.abc import Sequence |
| [`torch/_C/_nvtx.pyi`](../../../../OSS/pytorch/torch/_C/_nvtx.pyi) | .pyi text/data; first record: def rangePushA(message: str) -&gt; int: ... |
| [`torch/_C/_onnx.pyi`](../../../../OSS/pytorch/torch/_C/_onnx.pyi) | .pyi text/data; first record: from enum import Enum |
| [`torch/_C/_profiler.pyi`](../../../../OSS/pytorch/torch/_C/_profiler.pyi) | .pyi text/data; first record: from enum import Enum |
| [`torch/_C/_verbose.pyi`](../../../../OSS/pytorch/torch/_C/_verbose.pyi) | .pyi text/data; first record: def mkl_set_verbose(enable: int) -&gt; int: ... |
| [`torch/_C/build.bzl`](../../../../OSS/pytorch/torch/_C/build.bzl) | Build/configuration source; key forms: define_targets |
| [`torch/_C/return_types.pyi.in`](../../../../OSS/pytorch/torch/_C/return_types.pyi.in) | .in text/data; first record: from typing import Final, NoReturn |
| [`torch/_C_flatbuffer/__init__.pyi`](../../../../OSS/pytorch/torch/_C_flatbuffer/__init__.pyi) | .pyi text/data; first record: from torch._C import LiteScriptModule, ScriptModule |
| [`torch/_VF.py`](../../../../OSS/pytorch/torch/_VF.py) | Python module; top-level: VFModule; This makes the functions in torch._C._VariableFunctions available as torch._VF.&lt;funcname&gt; without mypy being able to find them. |
| [`torch/__config__.py`](../../../../OSS/pytorch/torch/__config__.py) | Python module; top-level: show, _cxx_flags, _cxx_compiler, parallel_info |
| [`torch/__future__.py`](../../../../OSS/pytorch/torch/__future__.py) | Python module; top-level: _overwrite_module_params_on_conversion, _swap_module_params_on_conversion, set_overwrite_module_params_on_conversion, get_overwrite_module_params_on_conversion, set_swap_module_params_… |
| [`torch/__init__.py`](../../../../OSS/pytorch/torch/__init__.py) | Python module; top-level: _running_with_deploy, __all__, _get_cuda_dep_paths, _preload_cuda_lib, _preload_cuda_deps, _load_global_deps, _PrimType; The torch package contains data structures for multi-dimensiona… |
| [`torch/_appdirs.py`](../../../../OSS/pytorch/torch/_appdirs.py) | Python module; top-level: __version__, __version_info__, unicode, user_data_dir, site_data_dir, user_config_dir, site_config_dir; This file is directly from https://github.com/ActiveState/appdirs/blob/3fe6a8377… |
| [`torch/_awaits/__init__.py`](../../../../OSS/pytorch/torch/_awaits/__init__.py) | Python module; top-level: __all__, W, _PyAwaitMeta, _Await |
| [`torch/_classes.py`](../../../../OSS/pytorch/torch/_classes.py) | Python module; top-level: _ClassNamespace, _Classes, classes |
| [`torch/_compile.py`](../../../../OSS/pytorch/torch/_compile.py) | Python module; top-level: _T, _P, _disable_dynamo, _disable_dynamo, _disable_dynamo; APIs related to torch.compile which lazily import torch._dynamo to avoid circular dependencies. |
| [`torch/_custom_class_base.py`](../../../../OSS/pytorch/torch/_custom_class_base.py) | Python module; top-level: _FakeScriptObject_cls, CustomClassBaseMeta, CustomClassBase, OpaqueBaseMeta, OpaqueBase |
| [`torch/_custom_op/__init__.py`](../../../../OSS/pytorch/torch/_custom_op/__init__.py) | Python module |
| [`torch/_custom_op/autograd.py`](../../../../OSS/pytorch/torch/_custom_op/autograd.py) | Python module; top-level: autograd_kernel_indirection, autograd_not_implemented, mark_non_differentiable, construct_autograd_kernel, gen_autograd_function, namedtuple_args_cls, namedtuple_args |
| [`torch/_custom_op/impl.py`](../../../../OSS/pytorch/torch/_custom_op/impl.py) | Python module; top-level: __all__, SUPPORTED_DEVICE_TYPE_TO_KEY, RESERVED_NS, warn_deprecated, custom_op, global_registry, CustomOp |
| [`torch/_custom_ops.py`](../../../../OSS/pytorch/torch/_custom_ops.py) | Python module; top-level: __all__, custom_op, impl, impl_abstract, impl_save_for_backward, impl_backward, _destroy |
| [`torch/_decomp/__init__.py`](../../../../OSS/pytorch/torch/_decomp/__init__.py) | Python module; top-level: __all__, _T, _P, global_decomposition_table, decomposition_table, pre_autograd_decomposition_table, meta_table |
| [`torch/_decomp/decompositions.py`](../../../../OSS/pytorch/torch/_decomp/decompositions.py) | Python module; top-level: DispatchKey, __all__, aten, Reduction, type_casts, compute_only_pw_cast_for_opmath, pw_cast_for_opmath |
| [`torch/_decomp/decompositions_for_jvp.py`](../../../../OSS/pytorch/torch/_decomp/decompositions_for_jvp.py) | Python module; top-level: decomposition_table, decomposition_table_for_jvp, register_decomposition, aten, maybe_register_decomposition, decomposition_table_for_jvp, register_decomposition_for_jvp |
| [`torch/_decomp/decompositions_for_rng.py`](../../../../OSS/pytorch/torch/_decomp/decompositions_for_rng.py) | Python module; top-level: aten, rng_decompositions, register_rng_decomposition, throw_on_non_cuda, rand, rand_like, PhiloxState |
| [`torch/_dispatch/__init__.py`](../../../../OSS/pytorch/torch/_dispatch/__init__.py) | Python module |
| [`torch/_dispatch/python.py`](../../../../OSS/pytorch/torch/_dispatch/python.py) | Python module; top-level: __all__, no_python_dispatcher, enable_python_dispatcher, enable_pre_dispatch, CROSSREF_FUNCTIONALIZE, _P, _T |
| [`torch/_dynamo/CLAUDE.md`](../../../../OSS/pytorch/torch/_dynamo/CLAUDE.md) | Documentation: torch/_dynamo; Architecture Overview; Key Abstractions; VariableTracker (`variables/`); opening: TorchDynamo is a Python-level JIT compiler that captures PyTorch programs into FX graphs by symbol… |
| [`torch/_dynamo/__init__.py`](../../../../OSS/pytorch/torch/_dynamo/__init__.py) | Python module; top-level: __all__, reset, reset_code_caches, get_recursion_limit, set_recursion_limit; TorchDynamo is a Python-level JIT compiler designed to make unmodified PyTorch programs faster. |
| [`torch/_dynamo/_trace_wrapped_higher_order_op.py`](../../../../OSS/pytorch/torch/_dynamo/_trace_wrapped_higher_order_op.py) | Python module; top-level: Tensor, __all__, zeros_and_scatter, _, _, ModIndex, mod_index; trace_wrapped(*args, fn) is equivalent to fn(*args), but with a twist: if you make_fx trace through this call, we will no… |
| [`torch/_dynamo/aot_compile.py`](../../../../OSS/pytorch/torch/_dynamo/aot_compile.py) | Python module; top-level: log, _EXTERNAL_DATA_HINT, _UNBOUND, _STALE_AFTER_THROW, _MISSING_GLOBAL_RE, _SHAPE_GUARD_GLOBAL_RE, _IMPORT_ALIAS_PREFIX |
| [`torch/_dynamo/aot_compile_types.py`](../../../../OSS/pytorch/torch/_dynamo/aot_compile_types.py) | Python module; top-level: _serialize_triton_kernel, _deserialize_triton_kernel, SerializableCallable, GraphModuleSerializableCallable, BundledAOTAutogradSerializableCallable |
| [`torch/_dynamo/backends/__init__.py`](../../../../OSS/pytorch/torch/_dynamo/backends/__init__.py) | Python module |
| [`torch/_dynamo/backends/common.py`](../../../../OSS/pytorch/torch/_dynamo/backends/common.py) | Python module; top-level: log, P, R, AotAutogradKwargs, AotAutograd, aot_autograd, mem_efficient_fusion_kwargs; This module provides common utilities and base classes for TorchDynamo backends. |
| [`torch/_dynamo/backends/cudagraphs.py`](../../../../OSS/pytorch/torch/_dynamo/backends/cudagraphs.py) | Python module; top-level: log, find_input_mutations, get_device_node_mapping, check_for_mutation_ignore_cuda_graph_managed_tensor, check_for_skip, get_device_index, get_stack_traces; This module implements CUDA… |
| [`torch/_dynamo/backends/debugging.py`](../../../../OSS/pytorch/torch/_dynamo/backends/debugging.py) | Python module; top-level: log, eager, make_eager_backend_with_torch_function_mode, make_eager_backend_with_torch_function_modes, eager_noexcept, pre_dispatch_eager, eager_debug; This module provides debugging b… |
| [`torch/_dynamo/backends/distributed.py`](../../../../OSS/pytorch/torch/_dynamo/backends/distributed.py) | Python module; top-level: log, ddp_graph_log, args_str, Bucket, bucket_has_external_output, pretty_print_buckets, has_higher_order_op; This module implements distributed training optimizations for TorchDynamo b… |
| [`torch/_dynamo/backends/inductor.py`](../../../../OSS/pytorch/torch/_dynamo/backends/inductor.py) | Python module; top-level: inductor; This module provides the TorchInductor backend integration for TorchDynamo. |
| [`torch/_dynamo/backends/onnxrt.py`](../../../../OSS/pytorch/torch/_dynamo/backends/onnxrt.py) | Python module; Placeholder for onnxruntime backend for dynamo |
| [`torch/_dynamo/backends/registry.py`](../../../../OSS/pytorch/torch/_dynamo/backends/registry.py) | Python module; top-level: log, CompiledFn, CompilerFn, _BACKENDS, _COMPILER_FNS, _BACKEND_TAGS, _default_backend; This module implements TorchDynamo's backend registry system for managing compiler backends. |
| [`torch/_dynamo/backends/tensorrt.py`](../../../../OSS/pytorch/torch/_dynamo/backends/tensorrt.py) | Python module; Placeholder for TensorRT backend for dynamo via torch-tensorrt |
| [`torch/_dynamo/backends/torchxla.py`](../../../../OSS/pytorch/torch/_dynamo/backends/torchxla.py) | Python module; top-level: log, openxla_eval, openxla_eval_boxed, xla_backend_helper, openxla |
| [`torch/_dynamo/backends/tvm.py`](../../../../OSS/pytorch/torch/_dynamo/backends/tvm.py) | Python module; top-level: tvm, has_tvm; This module provides TVM backend integration for TorchDynamo. |
| [`torch/_dynamo/bytecode_analysis.py`](../../../../OSS/pytorch/torch/_dynamo/bytecode_analysis.py) | Python module; top-level: TERMINAL_OPCODES, JUMP_OPCODES, JUMP_OPNAMES, HASLOCAL, HASFREE, stack_effect, get_indexof; This module provides utilities for analyzing and optimizing Python bytecode. |
| [`torch/_dynamo/bytecode_debugger.py`](../../../../OSS/pytorch/torch/_dynamo/bytecode_debugger.py) | Python module; top-level: _HAS_SYS_MONITORING, _BreakpointMarker, BREAKPOINT_MARKER, CodeInfo, DebuggerState, _DebugContext, debug; Bytecode debugger for Dynamo-optimized code. |
| [`torch/_dynamo/bytecode_transformation.py`](../../../../OSS/pytorch/torch/_dynamo/bytecode_transformation.py) | Python module; top-level: InstructionExnTabEntry, Instruction, _NotProvided, create_instruction, create_jump_absolute, is_jump_absolute, create_load_const; This module provides utilities for analyzing, transfor… |
| [`torch/_dynamo/cache_size.py`](../../../../OSS/pytorch/torch/_dynamo/cache_size.py) | Python module; top-level: log, CacheSizeRelevantForFrame, _get_weakref_from_f_locals, _has_same_id_matched_objs, compute_cache_size, is_recompilation, exceeds_recompile_limit |
| [`torch/_dynamo/callback.py`](../../../../OSS/pytorch/torch/_dynamo/callback.py) | Python module; top-level: CallbackTrigger, CallbackArgs, CompilationCallbackHandler, callback_handler, on_compile_start, on_compile_end; This module provides callback management functionality for TorchDynamo's … |
| [`torch/_dynamo/code_context.py`](../../../../OSS/pytorch/torch/_dynamo/code_context.py) | Python module; top-level: CodeContext, CodeContextDict, code_context; This module provides thread-safe code context management for TorchDynamo using weak references. |
| [`torch/_dynamo/codegen.py`](../../../../OSS/pytorch/torch/_dynamo/codegen.py) | Python module; top-level: _pregraph_marker_enter_template, _pregraph_marker_exit_template, _contains_unrealized_lazy_constant, GraphOutputEntry, PyCodegen; This module provides utilities for generating Python b… |
| [`torch/_dynamo/compiled_autograd.py`](../../../../OSS/pytorch/torch/_dynamo/compiled_autograd.py) | Python module; top-level: TURN_OFF_MSG, compiled_autograd_log, verbose_log, HookType, snapshot_verbose_logging_enabled, snapshot_cudagraph_enabled, maybe_clone; Provides functionality for compiling PyTorch's au… |
| [`torch/_dynamo/comprehension_graph_break.py`](../../../../OSS/pytorch/torch/_dynamo/comprehension_graph_break.py) | Python module; top-level: log, _get_comprehension_bytecode_prefix, ComprehensionAnalysis, _is_comprehension_start, _find_comprehension_end_for_ip, _analyze_comprehension, _handle_comprehension_graph_break |
| [`torch/_dynamo/comptime.py`](../../../../OSS/pytorch/torch/_dynamo/comptime.py) | Python module; top-level: ComptimeVar, ComptimeContext, _Comptime, comptime; This module provides the public comptime interface to TorchDynamo, enabling users to execute arbitrary Python code during symbolic ev… |
| [`torch/_dynamo/config.py`](../../../../OSS/pytorch/torch/_dynamo/config.py) | Python module; top-level: log_file_name, verbose, verify_correctness, debug_backend_override, debug_inductor_config_override, debug_dynamo_config_override, leaf_function_validate_outputs; Configuration module f… |
| [`torch/_dynamo/convert_frame.py`](../../../../OSS/pytorch/torch/_dynamo/convert_frame.py) | Python module; top-level: np, log, bytecode_log, graph_break_log, compile_lock, _T, _P; This module implements TorchDynamo's core frame conversion functionality, transforming Python frames into FX graphs. |
| [`torch/_dynamo/create_parameter_op.py`](../../../../OSS/pytorch/torch/_dynamo/create_parameter_op.py) | Python module; top-level: doc, TracableCreateParameter, tracable_create_parameter, new_parameter_placeholder, _TLS, do_not_convert_to_tracable_parameter, can_convert_to_tracable_parameter |
| [`torch/_dynamo/current_scope_id.py`](../../../../OSS/pytorch/torch/_dynamo/current_scope_id.py) | Python module; top-level: _current_scope_id, current_scope_id, enter_new_scope; Provides thread-local scope identification for SubgraphTracer instances. |
| [`torch/_dynamo/dce_extra_outputs.py`](../../../../OSS/pytorch/torch/_dynamo/dce_extra_outputs.py) | Python module; top-level: _HOPS_WITH_EXTRA_OUTPUTS, dce_hop_extra_outputs, _collect_all_subgraph_usages, _is_output_used, _dce_subgraph; DCE pass for unused extra outputs in HOP subgraphs. |
| [`torch/_dynamo/debug_utils.py`](../../../../OSS/pytorch/torch/_dynamo/debug_utils.py) | Python module; top-level: log, T, inductor_config, use_buck, extra_deps, extra_imports, cur_target; Debug utilities for TorchDynamo compilation and execution. |
| [`torch/_dynamo/decorators.py`](../../../../OSS/pytorch/torch/_dynamo/decorators.py) | Python module; top-level: _P, _R, FuncType, F, run, disable, _nonrecursive_disable_wrapper_code; This module provides decorators and utilities for controlling TorchDynamo's behavior during compilation. |
| [`torch/_dynamo/device_interface.py`](../../../../OSS/pytorch/torch/_dynamo/device_interface.py) | Python module; top-level: get_cuda_stream, caching_worker_device_properties, caching_worker_current_devices, DeviceInterface, DeviceGuard, CudaInterface, get_mtia_stream; Device abstraction layer for TorchDynam… |
| [`torch/_dynamo/distributed.py`](../../../../OSS/pytorch/torch/_dynamo/distributed.py) | Python module; top-level: log, _COMPILE_PG, _GUARD_PG, _COMPILE_SYNC_PG, get_compile_pg, get_guard_pg, _default_device_backends; Manages process groups for distributed compilation in TorchDynamo. |
| [`torch/_dynamo/dynamo_profiler.py`](../../../../OSS/pytorch/torch/_dynamo/dynamo_profiler.py) | Python module; top-level: FunctionTraceTiming, ProfilerStackEntry, DynamoProfilerState; Dynamo Profiler - tracks where Dynamo spends time during compilation. |
| [`torch/_dynamo/eval_frame.py`](../../../../OSS/pytorch/torch/_dynamo/eval_frame.py) | Python module; top-level: log, _next_isolate_recompiles_id, always_optimize_code_objects, null_context, Unset, cached_backends, unset; This module implements the core frame evaluation handler for TorchDynamo's … |
| [`torch/_dynamo/exc.py`](../../../../OSS/pytorch/torch/_dynamo/exc.py) | Python module; top-level: exportdb_error_message, log, graph_breaks_log, _EXCEPTION_STATE_ATTRS_TO_DROP, _SerializedException, _safe_inner_exception, _safe_exception_state |
| [`torch/_dynamo/external_utils.py`](../../../../OSS/pytorch/torch/_dynamo/external_utils.py) | Python module; top-level: _P, _R, wrap_inline, call_hook, wrap_numpy, FakeBackwardCFunction, call_backward; This module contains utility functions that are explicitly allowed to be called during TorchDynamo com… |
| [`torch/_dynamo/funcname_cache.py`](../../../../OSS/pytorch/torch/_dynamo/funcname_cache.py) | Python module; top-level: cache, clearcache, _add_file, get_funcname; This module provides functionality for caching and looking up fully qualified function and class names from Python source files by line numb… |
| [`torch/_dynamo/functional_export.py`](../../../../OSS/pytorch/torch/_dynamo/functional_export.py) | Python module; top-level: T, log, post_process_error_msg, EXPORT_ROOT_REPLACEMENTS, clean_export_root_string, clean_nn_module_stack_and_source_fn, clean_export_root |
| [`torch/_dynamo/graph_break_hints.py`](../../../../OSS/pytorch/torch/_dynamo/graph_break_hints.py) | Python module; top-level: USER_ERROR, DYNAMO_BUG, DIFFICULT, FUNDAMENTAL, SUPPORTABLE, CAUSED_BY_EARLIER_GRAPH_BREAK, INFERENCE_MODE |
| [`torch/_dynamo/graph_break_registry.json`](../../../../OSS/pytorch/torch/_dynamo/graph_break_registry.json) | JSON data/config; inspect entries as data/config |
| [`torch/_dynamo/graph_bytecode_inputs.py`](../../../../OSS/pytorch/torch/_dynamo/graph_bytecode_inputs.py) | Python module; top-level: PyCodegen, index_to_external_object_weakref, keep_alive, stash_graph_created_object, CURRENT_STREAM_INDEX, _UnusedCurrentStream, unused_current_stream |
| [`torch/_dynamo/graph_deduplication.py`](../../../../OSS/pytorch/torch/_dynamo/graph_deduplication.py) | Python module; top-level: UsageIndex, log, last_node_to_additional_deps, apply_graph_deduplication, _replace_region_with_subgraph, _get_external_inputs, _get_all_output_indices; This module implements graph ded… |
| [`torch/_dynamo/graph_id_filter.py`](../../../../OSS/pytorch/torch/_dynamo/graph_id_filter.py) | Python module; top-level: log, GraphIdFilter, T, _GraphRouterBase, GraphBackendRouter, GraphConfigRouter, _get_override_for_compile_id |
| [`torch/_dynamo/graph_region_tracker.py`](../../../../OSS/pytorch/torch/_dynamo/graph_region_tracker.py) | Python module; top-level: T, Node, Region, IdenticalNodes, GlobalStateKey, log, graph_expansion_log; This module provides functionality for tracking and managing regions in computational graphs. |
| [`torch/_dynamo/graph_utils.py`](../../../../OSS/pytorch/torch/_dynamo/graph_utils.py) | Python module; top-level: _get_flat_args, _get_flat_args_unique, _detect_cycles, _DEVICE_NAMING_METHODS, _graph_device_types |
| [`torch/_dynamo/guards.py`](../../../../OSS/pytorch/torch/_dynamo/guards.py) | Python module; top-level: guard_manager_testing_hook_fn, _COUNT_ITERATOR_TYPE, T, log, guards_log, recompiles_log, recompiles_verbose_log; Core guard system for Dynamo that detects when compiled code needs to b… |
| [`torch/_dynamo/hooks.py`](../../../../OSS/pytorch/torch/_dynamo/hooks.py) | Python module; top-level: Hooks; Hook system for Dynamo's guard functionality. |
| [`torch/_dynamo/logging.py`](../../../../OSS/pytorch/torch/_dynamo/logging.py) | Python module; top-level: disable_progress, get_loggers, _step_counter, get_step_logger; Logging utilities for Dynamo and Inductor. |
| [`torch/_dynamo/metrics_context.py`](../../../../OSS/pytorch/torch/_dynamo/metrics_context.py) | Python module; top-level: log, TopN, OnExitType, MetricsContext, RuntimeMetricsContext; Metrics collection and management system for Dynamo. |
| [`torch/_dynamo/mutation_guard.py`](../../../../OSS/pytorch/torch/_dynamo/mutation_guard.py) | Python module; top-level: unpatched_nn_module_init, MutationTracker, watch, ensure_patched, _GenerationTracker, GenerationTracker, is_dynamic_nn_module; Mutation tracking and dynamic module detection system for… |
| [`torch/_dynamo/output_graph.py`](../../../../OSS/pytorch/torch/_dynamo/output_graph.py) | Python module; top-level: log, graph_tabular_log, graph_code_log, graph_sizes_log, trace_call_log, RootGuardManager, TensorMetadataDim; Core graph building functionality for PyTorch's Dynamo system. |
| [`torch/_dynamo/package.py`](../../../../OSS/pytorch/torch/_dynamo/package.py) | Python module; top-level: logger, _CODE_CACHE, _code_cache, SerializedCode, _Missing, _PRUNED_VALUE_PID, FunctionPicklerBase; This module provides the infrastructure for creating and managing compile package fo… |
| [`torch/_dynamo/pgo.py`](../../../../OSS/pytorch/torch/_dynamo/pgo.py) | Python module; top-level: ReservedWorkflowIdUserError, log, symbolic_shape_log, LOCK_TIMEOUT, _hash_containing_file, _get_closure_content, _get_cell_hash_content; Profile Guided Optimization (PGO) implementatio… |
| [`torch/_dynamo/polyfills/__init__.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/__init__.py) | Python module; top-level: T, U, C, NoEnterTorchFunctionMode, _fn_with_ctx, index, repeat; Python polyfills for common builtins. |
| [`torch/_dynamo/polyfills/_collections.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/_collections.py) | Python module; top-level: __all__, T; Python polyfills for builtins |
| [`torch/_dynamo/polyfills/builtins.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/builtins.py) | Python module; top-level: __all__, _T, all, any, enumerate, sum, _CallableIterator; Python polyfills for builtins |
| [`torch/_dynamo/polyfills/copy.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/copy.py) | Python module; top-level: __all__, T, reduce_ex_user_defined_object; Python polyfills for copy |
| [`torch/_dynamo/polyfills/functools.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/functools.py) | Python module; top-level: __all__, _T, _U, _KeyWrapper, cmp_to_key, reduce; Python polyfills for functools |
| [`torch/_dynamo/polyfills/fx.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/fx.py) | Python module; top-level: map_arg, map_aggregate, __all__ |
| [`torch/_dynamo/polyfills/heapq.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/heapq.py) | Python module; top-level: _T, py_heapq, __all__, _heapify_max, _heappop_max, _heapreplace_max, heapify; Python polyfills for heapq |
| [`torch/_dynamo/polyfills/io.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/io.py) | Python module; top-level: __all__, text_encoding; Python polyfills for _io |
| [`torch/_dynamo/polyfills/itertools.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/itertools.py) | Python module; top-level: __all__, _T, _U, _Predicate, _T1, _T2, accumulate; Python polyfills for itertools |
| [`torch/_dynamo/polyfills/loader.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/loader.py) | Python module; top-level: POLYFILLED_MODULE_NAMES, POLYFILLED_MODULES |
| [`torch/_dynamo/polyfills/operator.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/operator.py) | Python source: attrgetter, attrgetter, attrgetter, resolve_attr, getter, getter, concat, countOf |
| [`torch/_dynamo/polyfills/os.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/os.py) | Python module; top-level: __all__, fspath; Python polyfills for os |
| [`torch/_dynamo/polyfills/pytree.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/pytree.py) | Python module; top-level: __all__, _T, _KT, _VT, _, __name, tree_is_leaf; Python polyfills for torch.utils.pytree |
| [`torch/_dynamo/polyfills/struct.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/struct.py) | Python module; top-level: __all__, pack, unpack; Python polyfills for struct |
| [`torch/_dynamo/polyfills/sys.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/sys.py) | Python module; top-level: __all__, intern, getrecursionlimit, get_int_max_str_digits, set_int_max_str_digits; Python polyfills for sys |
| [`torch/_dynamo/polyfills/tensor.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/tensor.py) | Python module; top-level: make_subclass, tensor_pynew, __all__ |
| [`torch/_dynamo/polyfills/torch_c_nn.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/torch_c_nn.py) | Python module; top-level: _parse_to_polyfill, get_swap_module_params_on_conversion_polyfill, _has_compatible_shallow_copy_type_polyfill, __all__; Polyfills for torch._C._nn functions. |
| [`torch/_dynamo/polyfills/traceback.py`](../../../../OSS/pytorch/torch/_dynamo/polyfills/traceback.py) | Python module; top-level: __all__, extract_tb, clear_frames; Python polyfills for traceback |
| [`torch/_dynamo/precompile_context.py`](../../../../OSS/pytorch/torch/_dynamo/precompile_context.py) | Python module; top-level: T, logger, BackendCacheArtifact, EagerCacheArtifact, BypassDynamoCacheEntry, PrecompileContext; Classes and implementations related to precompile |
| [`torch/_dynamo/precompile_package.py`](../../../../OSS/pytorch/torch/_dynamo/precompile_package.py) | Python module; top-level: log, _ALLOW_EMPTY_GRAPHS, FROZEN_KERNEL_PINS, _frozen_kernel_config, CAPTURE_INDUCTOR_PATCH, UNCACHED_INDUCTOR_OPTIONS, _check_capture_options; Helpers behind the multi-graph precompil… |
| [`torch/_dynamo/profiler.py`](../../../../OSS/pytorch/torch/_dynamo/profiler.py) | Python module; top-level: ProfileMetrics, ProfileResult, should_print_missing, print_missing, Profiler, fx_insert_profiling; Dynamo profiling implementation. |
| [`torch/_dynamo/replay_record.py`](../../../../OSS/pytorch/torch/_dynamo/replay_record.py) | Python module; top-level: dill, ModuleRecord, DummyModule, ExecutionRecord, ExecutionRecorder |
| [`torch/_dynamo/repro/__init__.py`](../../../../OSS/pytorch/torch/_dynamo/repro/__init__.py) | Python module; top-level: log, _MinifierSanityResult, _minifier_sanity_guard, ReproOptions |
| [`torch/_dynamo/repro/after_aot.py`](../../../../OSS/pytorch/torch/_dynamo/repro/after_aot.py) | Python source: Autotuner, JITFunction, Heuristics, TritonConstexpr, _find_repeat_interleave_constraints, GroupInfo, _extract_distributed_info, setup_fake_process_groups |
| [`torch/_dynamo/repro/after_dynamo.py`](../../../../OSS/pytorch/torch/_dynamo/repro/after_dynamo.py) | Python module; top-level: log, inductor_config, use_buck, _accuracy_fails, WrapBackendDebug, wrap_backend_debug, generate_dynamo_fx_repro_string; Utilities for reproducing and debugging issues in Dynamo after g… |
| [`torch/_dynamo/repro/aoti.py`](../../../../OSS/pytorch/torch/_dynamo/repro/aoti.py) | Python module; top-level: log, inductor_config, use_buck, AOTIMinifierError, dump_to_minify, get_module_string, save_graph_repro_ep; Utilities for debugging and reproducing issues in Ahead of Time with Inductor… |
| [`torch/_dynamo/resume_execution.py`](../../../../OSS/pytorch/torch/_dynamo/resume_execution.py) | Python module; top-level: CO_OPTIMIZED, CO_NEWLOCALS, CO_VARARGS, CO_VARKEYWORDS, CO_NESTED, CO_GENERATOR, CO_NOFREE; This module provides functionality for resuming Python execution at specific points in code,… |
| [`torch/_dynamo/side_effects.py`](../../../../OSS/pytorch/torch/_dynamo/side_effects.py) | Python module; top-level: side_effects_log, SideEffectReplayContext, SideEffectReplayMatcher, SideEffectReplayCodegen, SideEffectReplayHandlerDecorator, SideEffectReplayHandler, _SideEffectReplayRegistry; Side … |
| [`torch/_dynamo/source.py`](../../../../OSS/pytorch/torch/_dynamo/source.py) | Python module; top-level: _GUARD_SOURCE_SPECIALIZED_NN_MODULE, _GUARD_SOURCE_UNSPECIALIZED_NN_MODULE, _GUARD_SOURCE_UNSPECIALIZED_BUILTIN_NN_MODULE, _GUARD_SOURCE_FSDP_MODULE, is_constant_source, _get_source_de… |
| [`torch/_dynamo/symbolic_convert.py`](../../../../OSS/pytorch/torch/_dynamo/symbolic_convert.py) | Python module; top-level: log, graph_break_log, trace_call_log, trace_source_log, trace_bytecode_log, tls, UNNAMED_SCOPE_PREFIX; Core module responsible for converting Python bytecode into TorchDynamo's symboli… |
| [`torch/_dynamo/tensor_version_op.py`](../../../../OSS/pytorch/torch/_dynamo/tensor_version_op.py) | Python module; top-level: _tensor_version, _tensor_version_fake, _unsafe_set_version_counter, _tensor_version_functional, _unsafe_set_version_counter_functional; This module implements tensor version operations… |
| [`torch/_dynamo/test_case.py`](../../../../OSS/pytorch/torch/_dynamo/test_case.py) | Python module; top-level: log, _AutocastStateSpec, _AutocastState, _autocast_nesting, _restore_autocast_nesting, _autocast_state_specs, _snapshot_autocast_state; Testing utilities for Dynamo, providing a specia… |
| [`torch/_dynamo/test_dont_skip_tracing_functions.py`](../../../../OSS/pytorch/torch/_dynamo/test_dont_skip_tracing_functions.py) | Python module; top-level: f1, f2, f3, f4, f5, f6; Functions used to test torch._dynamo.dont_skip_tracing. |
| [`torch/_dynamo/test_minifier_common.py`](../../../../OSS/pytorch/torch/_dynamo/test_minifier_common.py) | Python module; top-level: _decode_subprocess_output, MinifierTestResult, MinifierTestBase; Common utilities for testing Dynamo's minifier functionality. |
| [`torch/_dynamo/testing.py`](../../../../OSS/pytorch/torch/_dynamo/testing.py) | Python module; top-level: np, unsupported, three, log, _P, clone_me, remove_optimized_module_prefix; Testing utilities and infrastructure for Dynamo. |
| [`torch/_dynamo/trace_rules.py`](../../../../OSS/pytorch/torch/_dynamo/trace_rules.py) | Python module; top-level: np, manual_torch_name_rule_map, _GENERATOR_METHODS_THAT_GRAPH_BREAK, torch_c_binding_in_graph_functions, torch_non_c_binding_in_graph_functions, torch_name_rule_map, get_torch_obj_rule… |
| [`torch/_dynamo/types.py`](../../../../OSS/pytorch/torch/_dynamo/types.py) | Python module; top-level: FrameState, GuardFail, GuardFilterEntry, GuardFn, GuardedCode, ConvertFrameReturn, wrap_guarded_code; This module contains the core type definitions and protocols used throughout Dynam… |
| [`torch/_dynamo/utils.py`](../../../../OSS/pytorch/torch/_dynamo/utils.py) | Python module; top-level: T, T1, T2, T3, T4, T5, T6; Utility functions and classes used throughout the TorchDynamo system. |
| [`torch/_dynamo/variables/__init__.py`](../../../../OSS/pytorch/torch/_dynamo/variables/__init__.py) | Python module; top-level: __all__; This package implements variable tracking and symbolic execution capabilities for Dynamo, which are essential for converting Python code into FX graphs. |
| [`torch/_dynamo/variables/base.py`](../../../../OSS/pytorch/torch/_dynamo/variables/base.py) | Python module; top-level: REPR_ADDRESS_PLACEHOLDER, _RICHCOMPARE_OPS, log, SourceLocation, _vt_active_calls, SourceType, MutationType; Core variable tracking functionality for Dynamo. |
| [`torch/_dynamo/variables/builder.py`](../../../../OSS/pytorch/torch/_dynamo/variables/builder.py) | Python module; top-level: log, static_inputs_log, symbolic_shape_log, VTTypeAlias, T, DimList, safe_has_grad; This module contains classes and utilities for building variable trackers in Dynamo. |
| [`torch/_dynamo/variables/builtin.py`](../../../../OSS/pytorch/torch/_dynamo/variables/builtin.py) | Python module; top-level: log, IN_PLACE_DESUGARING_MAP, _HandlerCallback, _TrackersType, _OPERATOR_TO_DUNDER, bin_ops, bin_int_ops; Built-in function and type variable tracking for TorchDynamo's symbolic execut… |
| [`torch/_dynamo/variables/constant.py`](../../../../OSS/pytorch/torch/_dynamo/variables/constant.py) | Python module; top-level: _constant_method, _constant_getter, ConstantTables, constant_type_tables, SlotImpl, ConstantVariable, IntConstantVariable; Constant variable tracking in Dynamo. |
| [`torch/_dynamo/variables/ctx_manager.py`](../../../../OSS/pytorch/torch/_dynamo/variables/ctx_manager.py) | Python module; top-level: log, ContextWrappingVariable, GenericContextWrappingVariable, RecordFunctionVariable, RepararametrizeModuleContextVariable, GradInplaceRequiresGradCtxManagerVariable, TemporarilyPopInt… |
| [`torch/_dynamo/variables/descriptors.py`](../../../../OSS/pytorch/torch/_dynamo/variables/descriptors.py) | Python module; top-level: DescriptorTypes, _is_c_struct_member, _check_descriptor_obj_type, descr_repr, _vt_cls_modeling, DescriptorVariable, WrapperDescriptorVariable; Variable trackers for CPython descriptor … |
| [`torch/_dynamo/variables/dicts.py`](../../../../OSS/pytorch/torch/_dynamo/variables/dicts.py) | Python module; top-level: _get_literal_key, _contains_nan, _guard_nan_key, pydict_check, pydict_checkexact, _is_set_or_dictview, ConstDictVariable; Dictionary-related variable tracking classes for PyTorch Dynam… |
| [`torch/_dynamo/variables/distributed.py`](../../../../OSS/pytorch/torch/_dynamo/variables/distributed.py) | Python module; top-level: DistributedVariable, is_from_local, is_constant_pg_functions, WorldMetaClassVariable, BackwardHookVariable; Distributed computing variable tracking classes for PyTorch Dynamo. |
| [`torch/_dynamo/variables/exception.py`](../../../../OSS/pytorch/torch/_dynamo/variables/exception.py) | Python module; top-level: FrameSummaryVariable, FrameVariable, TracebackVariable, ExceptionVariable, StopIterationVariable, _set_kwarg_attr, _KwargAttrExceptionVariable; This module contains miscellaneous varia… |
| [`torch/_dynamo/variables/functions.py`](../../../../OSS/pytorch/torch/_dynamo/variables/functions.py) | Python module; top-level: _F, CO_VARARGS, CO_VARKEYWORDS, _SUPPORTED_TREE_MAP_KWARGS, _TREE_MAP_ONLY_SUPPORTED_KWARGS, _TIME_FUNCTION_NAMES, PT2_ISSUE_TRACKER_URL; Function-related variable tracking classes for… |
| [`torch/_dynamo/variables/hashable.py`](../../../../OSS/pytorch/torch/_dynamo/variables/hashable.py) | Python module; top-level: raise_unhashable, is_hashable, RawHash, HashableTracker; Hashability utilities for PyTorch Dynamo variable tracking. |
| [`torch/_dynamo/variables/higher_order_ops.py`](../../../../OSS/pytorch/torch/_dynamo/variables/higher_order_ops.py) | Python module; top-level: P, R, HOP_VT_Alias, log, hc_log, SetSubgraphInputs, OutputSpec; This module contains classes and utilities for handling higher-order operators in Dynamo. |
| [`torch/_dynamo/variables/invoke_subgraph.py`](../../../../OSS/pytorch/torch/_dynamo/variables/invoke_subgraph.py) | Python module; top-level: log, hc_log, InputTag, InputFingerprint, is_constant_like, classify_vt, build_input_fingerprint; This module contains the InvokeSubgraphHigherOrderVariable class and its supporting hel… |
| [`torch/_dynamo/variables/iter.py`](../../../../OSS/pytorch/torch/_dynamo/variables/iter.py) | Python module; top-level: _CHAIN_FROM_ITERABLE, _REPEAT_SIGNATURE, MAX_ITERATOR_LIMIT, is_iterator_exhausted, ItertoolsVariable, IteratorVariable, ChainVariable; This module provides iterator-related variable t… |
| [`torch/_dynamo/variables/lazy.py`](../../../../OSS/pytorch/torch/_dynamo/variables/lazy.py) | Python module; top-level: LazyCache, ComputedLazyCache, LazyVariableTracker, LazyConstantVariable, ComputedLazyConstantVariable, LazySymNodeFormatString, _create_realize_and_forward |
| [`torch/_dynamo/variables/lists.py`](../../../../OSS/pytorch/torch/_dynamo/variables/lists.py) | Python module; top-level: pytuple_checkexact, pytuple_check, pylist_check, pylist_checkexact, _cpython_has_simple_slice_bug, BaseListVariable, RangeVariable; Variable tracking implementations for list-like data… |
| [`torch/_dynamo/variables/memory.py`](../../../../OSS/pytorch/torch/_dynamo/variables/memory.py) | Python module; top-level: _get_mempool_by_index, _current_cuda_device_source, begin_mempool, _, end_mempool, _, CUDAMemPoolVariable |
| [`torch/_dynamo/variables/misc.py`](../../../../OSS/pytorch/torch/_dynamo/variables/misc.py) | Python module; top-level: SuperVariable, UnknownVariable, DelayGraphBreakVariable, ComptimeVariable, CellVariable, NewGlobalVariable, produce_trampoline_autograd_apply; This module contains miscellaneous variab… |
| [`torch/_dynamo/variables/nn_module.py`](../../../../OSS/pytorch/torch/_dynamo/variables/nn_module.py) | Python module; top-level: initialize_lazy_module, record_nn_module_stack, guard_to_detect_forward_monkeypatching, guard_to_detect_forward_partial_monkeypatching, guard_to_detect_forward_partial_value, NNModuleV… |
| [`torch/_dynamo/variables/object_protocol.py`](../../../../OSS/pytorch/torch/_dynamo/variables/object_protocol.py) | Python module; top-level: vt_identity_compare, binop_type_error, _get_cached_slots, type_implements_sq_slot, type_implements_mp_slot, Py_TPFLAGS_DISALLOW_INSTANTIATION, Py_TPFLAGS_IMMUTABLETYPE; Dynamo implemen… |
| [`torch/_dynamo/variables/optimizer.py`](../../../../OSS/pytorch/torch/_dynamo/variables/optimizer.py) | Python module; top-level: ArgMappingException, GuardInstallException, perf_hint_log, _is_static_for_cudagraphs, OptimizerVariable, OptimizerCapturableVariable; This module implements variable tracking for PyTor… |
| [`torch/_dynamo/variables/script_object.py`](../../../../OSS/pytorch/torch/_dynamo/variables/script_object.py) | Python module; top-level: _P, _T, _raise_hard_error_if_graph_break, CustomClassVariable, CustomClassObjectVariable; This module implements variable tracking for TorchScript objects during Dynamo tracing. |
| [`torch/_dynamo/variables/sdpa.py`](../../../../OSS/pytorch/torch/_dynamo/variables/sdpa.py) | Python module; top-level: PARAM_NAMES, SDPAParamsVariable |
| [`torch/_dynamo/variables/sets.py`](../../../../OSS/pytorch/torch/_dynamo/variables/sets.py) | Python module; top-level: pyanyset_check, pyanyset_checkexact, pyset_check, set_copy, BaseSetVariable, SetVariable, OrderedSetClassVariable; Set-related variable tracking classes for PyTorch Dynamo. |
| [`torch/_dynamo/variables/streams.py`](../../../../OSS/pytorch/torch/_dynamo/variables/streams.py) | Python module; top-level: Tensor, new_event, new_stream, _codegen_current_stream, get_current_stream, _get_stream_by_index, _get_event_by_index |
| [`torch/_dynamo/variables/tensor.py`](../../../../OSS/pytorch/torch/_dynamo/variables/tensor.py) | Python module; top-level: log, _create_internal_torch_function, supported_tensor_comparison_ops, supported_const_comparison_ops, supported_comparison_ops, supported_tensor_comparison_op_values, supported_const_… |
| [`torch/_dynamo/variables/torch.py`](../../../../OSS/pytorch/torch/_dynamo/variables/torch.py) | Python module; top-level: V, T, log, _create_internal_torch_function, _is_supported_out_tensor_layout, supported_ctx_manager_classes, REWRITE_OPS_TO_TENSOR_SIZE_METHOD; This module implements variable tracking … |
| [`torch/_dynamo/variables/torch_function.py`](../../../../OSS/pytorch/torch/_dynamo/variables/torch_function.py) | Python module; top-level: bin_ops, bin_int_ops, un_int_ops, tensor_and_int_ops, un_ops, banned_attrs, TorchFunctionModeVariable; TorchDynamo support for __torch_function__ tensor subclasses. |
| [`torch/_dynamo/variables/user_defined.py`](../../../../OSS/pytorch/torch/_dynamo/variables/user_defined.py) | Python module; top-level: _SAFE_C_SLOTS, _safe_c_slots, _normalize_custom_hash, _safe_c_tp_hash_funcs, _STANDARD_SETATTRS, _STANDARD_DELATTRS, is_standard_setattr; This module contains variable classes for hand… |
| [`torch/_environment.py`](../../../../OSS/pytorch/torch/_environment.py) | Python module; top-level: is_fbcode, is_prod |
| [`torch/_guards.py`](../../../../OSS/pytorch/torch/_guards.py) | Python module; top-level: log, COMPILE_ID_PATTERN, CA_COMPILE_ID_PATTERN, CompileId, TraceId, GuardSource, GuardBuilderBase |
| [`torch/_jit_internal.py`](../../../../OSS/pytorch/torch/_jit_internal.py) | Python module; top-level: HasGetattr, _P, _R, BuiltinUnionType, LockType, boolean_dispatched, FAKE_FILENAME_PREFIX; The weak_script annotation needs to be here instead of inside torch/jit/ so it can be used in … |
| [`torch/_linalg_utils.py`](../../../../OSS/pytorch/torch/_linalg_utils.py) | Python module; top-level: is_sparse, get_floating_dtype, matmul, bform, qform, basis, symeig; Various linear algebra utility methods for internal use. |
| [`torch/_lobpcg.py`](../../../../OSS/pytorch/torch/_lobpcg.py) | Python module; top-level: __all__, _symeig_backward_complete_eigenspace, _polynomial_coefficients_given_roots, _polynomial_value, _matrix_polynomial_value, _vector_polynomial_value, _symeig_backward_partial_eig… |
| [`torch/_lowrank.py`](../../../../OSS/pytorch/torch/_lowrank.py) | Python module; top-level: __all__, get_approximate_basis, svd_lowrank, _svd_lowrank, pca_lowrank; Implement various linear algebra algorithms for low rank matrices. |
| [`torch/_meta_registrations.py`](../../../../OSS/pytorch/torch/_meta_registrations.py) | Python module; top-level: _T, _P, aten, _meta_lib_dont_use_me_use_register_meta, ceil_div, round_up, register_meta |
| [`torch/_opaque_base.py`](../../../../OSS/pytorch/torch/_opaque_base.py) | Python module; top-level: log |
| [`torch/_ops.py`](../../../../OSS/pytorch/torch/_ops.py) | Python module; top-level: _T, _P, _SET_GLOBAL_FLAGS, dl_open_guard, _PyKernelDict, OperatorBase, resolve_key |
| [`torch/_precompile.py`](../../../../OSS/pytorch/torch/_precompile.py) | Python module; top-level: log, __all__, _CACHE_FORMAT, _CACHE_VERSION, _MAKE_FX_ASSERT_PINS, _ModuleIndex, _MarkSpec; Ahead-of-time precompilation: the internals behind the public ``torch.compiler.precompile`` … |
| [`torch/_precompile_driver.py`](../../../../OSS/pytorch/torch/_precompile_driver.py) | Python module; top-level: _import_custom_op_modules, _extract_param_buffers, _fail, _check_structure, _eager_forward, _inductor_forward, _build_multigraph_forward; Runtime driver for torch.compiler.precompile a… |
| [`torch/_python_dispatcher.py`](../../../../OSS/pytorch/torch/_python_dispatcher.py) | Python module; top-level: PythonDispatcher |
| [`torch/_size_docs.py`](../../../../OSS/pytorch/torch/_size_docs.py) | Python module; top-level: add_docstr_all; Adds docstrings to torch.Size functions |
| [`torch/_sources.py`](../../../../OSS/pytorch/torch/_sources.py) | Python module; top-level: get_source_lines_and_file, normalize_source_lines, SourceContext, make_source_context, fake_range, ParsedDef, parse_def |
| [`torch/_storage_docs.py`](../../../../OSS/pytorch/torch/_storage_docs.py) | Python module; top-level: storage_classes, add_docstr_all; Adds docstrings to Storage functions |
| [`torch/_streambase.py`](../../../../OSS/pytorch/torch/_streambase.py) | Python module; top-level: _StreamBase, _EventBase |
| [`torch/_tensor.py`](../../../../OSS/pytorch/torch/_tensor.py) | Python module; top-level: _P, _TensorLike, _handle_torch_function_and_wrap_type_error_to_not_implemented, _rebuild_from_type, _rebuild_from_type_v2, _dtype_to_typestr, Tensor |
| [`torch/_tensor_docs.py`](../../../../OSS/pytorch/torch/_tensor_docs.py) | Python module; top-level: add_docstr_all, common_args, new_common_args; Adds docstrings to Tensor functions |
| [`torch/_tensor_iterator.py`](../../../../OSS/pytorch/torch/_tensor_iterator.py) | Python module; top-level: __all__, TensorIterator, binary_op, binary_float_op, comparison_op, unary_op, unary_float_op; Python access to ATen's TensorIterator build pipeline. |
| [`torch/_tensor_str.py`](../../../../OSS/pytorch/torch/_tensor_str.py) | Python module; top-level: __PrinterOptions, PRINT_OPTS, set_printoptions, get_printoptions, printoptions, tensor_totype, _Formatter |
| [`torch/_thread_safe_fork.py`](../../../../OSS/pytorch/torch/_thread_safe_fork.py) | Python module |
| [`torch/_torch_docs.py`](../../../../OSS/pytorch/torch/_torch_docs.py) | Python module; top-level: parse_kwargs, merge_dicts, common_args, reduceops_common_args, multi_dim_common, single_dim_common, factory_common_args; Adds docstrings to functions defined in the torch._C module. |
| [`torch/_utils.py`](../../../../OSS/pytorch/torch/_utils.py) | Python module; top-level: _type, _to, _get_async_or_non_blocking, _get_restore_location, _rebuild_tensor, get_tensor_metadata, set_tensor_metadata |
| [`torch/_utils_internal.py`](../../../../OSS/pytorch/torch/_utils_internal.py) | Python module; top-level: _T, _P, log, _stale_checkout_artifacts, _installed_torch_dir, _compute_torch_parent, torch_parent |
| [`torch/_vmap_internals.py`](../../../../OSS/pytorch/torch/_vmap_internals.py) | Python module; top-level: in_dims_t, out_dims_t, _validate_and_get_batch_size, _num_outputs, _as_tuple, _create_batched_inputs, _unwrap_batched |
| [`torch/_weights_only_unpickler.py`](../../../../OSS/pytorch/torch/_weights_only_unpickler.py) | Python module; top-level: _blocklisted_modules, _marked_safe_globals_set, _add_safe_globals, _get_safe_globals, _clear_safe_globals, _remove_safe_globals, _safe_globals |
| [`torch/custom_class.h`](../../../../OSS/pytorch/torch/custom_class.h) | C/C++ source/header; notable declarations: InitLambda, class_ |
| [`torch/custom_class_detail.h`](../../../../OSS/pytorch/torch/custom_class_detail.h) | C/C++ source/header; notable declarations: arg, types, WrapMethod, Functor, BoxedProxy, TORCH_API |
| [`torch/extension.h`](../../../../OSS/pytorch/torch/extension.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/functional.py`](../../../../OSS/pytorch/torch/functional.py) | Python module; top-level: __all__, broadcast_tensors, broadcast_shapes, split, einsum, _meshgrid, stft |
| [`torch/header_only_apis.txt`](../../../../OSS/pytorch/torch/header_only_apis.txt) | Documentation: This file contains all the header-only C++ APIs/symbols in torch.; If a symbol is added in this file, it should be tested in a .cpp file; to guarantee that compiling these symbols do not require … |
| [`torch/hub.py`](../../../../OSS/pytorch/torch/hub.py) | Python module; top-level: _Faketqdm, __all__, HASH_REGEX, _PATH_SEP_PATTERN, _TRUSTED_REPO_OWNERS, ENV_GITHUB_TOKEN, ENV_TORCH_HOME |
| [`torch/library.h`](../../../../OSS/pytorch/torch/library.h) | C/C++ source/header; notable declarations: NoInferSchemaTag, _RegisterOrVerify, class_, TORCH_API, TorchLibraryInit, ClassNotSelected, SelectiveStr, Kind |
| [`torch/library.py`](../../../../OSS/pytorch/torch/library.py) | Python module; top-level: __all__, _T, _P, _impls, _defs, _reserved_namespaces, fallthrough_kernel |
| [`torch/overrides.py`](../../../../OSS/pytorch/torch/overrides.py) | Python module; top-level: __all__, _P, _R, _disable_user_warnings, get_ignored_functions, get_default_nowrap_functions, get_testing_overrides; Python implementation of ``__torch_function__`` While most of the t… |
| [`torch/py.typed`](../../../../OSS/pytorch/torch/py.typed) | Empty or comment-only .typed file; retained for build, tooling, or test structure. |
| [`torch/quasirandom.py`](../../../../OSS/pytorch/torch/quasirandom.py) | Python module; top-level: SobolEngine |
| [`torch/random.py`](../../../../OSS/pytorch/torch/random.py) | Python module; top-level: __all__, set_rng_state, get_rng_state, manual_seed, _manual_seed_impl, seed, _seed_custom_device |
| [`torch/return_types.py`](../../../../OSS/pytorch/torch/return_types.py) | Python module; top-level: __all__, all_return_types, return_types, pytree_register_structseq |
| [`torch/script.h`](../../../../OSS/pytorch/torch/script.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/serialization.py`](../../../../OSS/pytorch/torch/serialization.py) | Python module; top-level: __all__, DEFAULT_PROTOCOL, LONG_SIZE, INT_SIZE, SHORT_SIZE, MAGIC_NUMBER, PROTOCOL_VERSION |
| [`torch/storage.py`](../../../../OSS/pytorch/torch/storage.py) | Python module; top-level: __all__, _share_memory_lock, _share_memory_map, T, _throws_on_data_ptr_access, _StorageBase, _share_memory_lock_protected |
| [`torch/torch_version.py`](../../../../OSS/pytorch/torch/torch_version.py) | Python module; top-level: __all__, TorchVersion, __version__ |
| [`torch/types.py`](../../../../OSS/pytorch/torch/types.py) | Python module; top-level: __all__, _TensorOrTensors, _TensorOrOptionalTensors, _TensorOrTensorsOrGradEdge, _size, _symsize, _dispatchkey |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 41 — PyTorch Custom Operators](../../../originals/inference-engineering-curriculum/modules/41-pytorch-custom-operators.md)
- [Module 42 — Compiler Stack: Dynamo, Inductor, and Triton](../../../originals/inference-engineering-curriculum/modules/42-compiler-stack-dynamo-inductor-and-triton.md)
- [Module 01 — Systems Workflow for PyTorch](../../../originals/pytorch-systems-and-deployment-curriculum/modules/01-systems-workflow-for-pytorch.md)
- [Module 03 — Python Performance and Data Model](../../../originals/pytorch-systems-and-deployment-curriculum/modules/03-python-performance-and-data-model.md)
- [Module 07 — Tensor Storage, Views, Strides, and Layouts](../../../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md)
- [Module 15 — Randomness, Determinism, and Reproducibility](../../../originals/pytorch-systems-and-deployment-curriculum/modules/15-randomness-determinism-and-reproducibility.md)
- [Module 16 — Serialization, Checkpoints, and Model Artifacts](../../../originals/pytorch-systems-and-deployment-curriculum/modules/16-serialization-checkpoints-and-model-artifacts.md)
- [Module 30 — `torch.compile` and TorchDynamo](../../../originals/pytorch-systems-and-deployment-curriculum/modules/30-torch-compile-and-torchdynamo.md)
- [Module 31 — Guards, Recompilation, and Dynamic Shapes](../../../originals/pytorch-systems-and-deployment-curriculum/modules/31-guards-recompilation-and-dynamic-shapes.md)
- [Module 36 — C++/CUDA Custom Operators](../../../originals/pytorch-systems-and-deployment-curriculum/modules/36-cpp-cuda-custom-operators.md)
- [Module 42 — Compiler Debugging, Minimization, and Regression Engineering](../../../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md)
- [Module 59 — PyTorch Source Tree and Build](../../../originals/pytorch-systems-and-deployment-curriculum/modules/59-pytorch-source-tree-and-build.md)
- [Project 01 — Tensor and Autograd Microscope](../../../originals/pytorch-systems-and-deployment-curriculum/projects/01-tensor-and-autograd-microscope.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
- [Week 02: Tensor shapes, layouts and C++ control flow](../../../weeks/week-02.md)
- [Week 04: Autograd, RAII and the first case study](../../../weeks/week-04.md)
- [Week 05: Checkpoints, CMake and model-state discipline](../../../weeks/week-05.md)
- [Week 06: Data pipelines, minimal training and Python/native boundaries](../../../weeks/week-06.md)
- [Week 09: Checkpoint parity and a small C++ forward path](../../../weeks/week-09.md)
- [Week 12: Buffer 1 — repair fundamentals and assess the first quarter](../../../weeks/week-12.md)
- [Week 15: FX graphs and torch.compile](../../../weeks/week-15.md)
- [Week 16: Guards, functionalization and compiler debugging](../../../weeks/week-16.md)
- [Week 18: Custom operators, dispatcher and native build boundaries](../../../weeks/week-18.md)
- [Week 19: CUDA programming and memory movement](../../../weeks/week-19.md)
- [Week 22: CUDA Graphs, profiling and optimization integration](../../../weeks/week-22.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 27: DDP, sharding and failure recovery](../../../weeks/week-27.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
- [Week 35: One upstream-quality contribution](../../../weeks/week-35.md)
- [Week 37: Regression suite and reproducible release](../../../weeks/week-37.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
