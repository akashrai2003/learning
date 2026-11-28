# Kernel package: control-plane

**Scope:** python/sglang/kernels/control-plane · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Kernel registry, architecture, numeric and plugin support defines dispatch and compatibility for SRT callers.

## How the files collaborate

The control plane connects operation specifications and capability checks to backend selection and call logging. Trace a real SRT caller through the selector to an implementation and verify that optional imports and unsupported-device errors remain lazy and actionable.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/README.md#L1-L25) | .md | Headings: `sglang.kernels` — unified kernel namespace; Layout; Agent-generated kernel backends: `kda_kernels/` and `cake_kernels/`; Plugin kernel backend: `plugin_kernels/`; TLX kernel back… |
| [python/sglang/kernels/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/__init__.py#L1-L25) | .py | doc: Unified public kernel namespace for SGLang (RFC #29630). |
| [python/sglang/kernels/fused_op.py :L172-L196](../../../../OSS/sglang/python/sglang/kernels/fused_op.py#L172-L196) | .py | doc: Unified multi-backend / multi-platform operator contract (RFC #29630, #26426). defines: _platform_key, _oot_dispatch_key, get_fused_op_backend, set_fused_op_backend, FusedOpTraceRecord… |
| [python/sglang/kernels/kernel_api_logging.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/kernel_api_logging.py#L28-L52) | .py | doc: Kernel API crash debugging helpers for SGLang. defines: _str_with_pid, _get_env, _parse_pattern, _setup_logger, _is_compiling, _timestamp, _is_cuda_graph_capture_active, _append_line … |
| [python/sglang/kernels/numerics.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/numerics.py#L11-L35) | .py | doc: Numerical primitives shared by bit-exact Triton kernels. defines: round_bf16_to_fp32, mul_rn_f32, div_rn_f32, rsqrt_approx_f32, cuda_rsqrtf, silu_approx_f32 |
| [python/sglang/kernels/registry.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/registry.py#L17-L41) | .py | doc: In-memory registry of :class:`KernelSpec` entries. defines: KernelRegistry, register_kernel |
| [python/sglang/kernels/selector.py :L33-L57](../../../../OSS/sglang/python/sglang/kernels/selector.py#L33-L57) | .py | doc: Device-aware fixed-path kernel resolution over the :data:`registry`. defines: _platform, select_kernel, _resolve, get_kernel |
| [python/sglang/kernels/spec.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/spec.py#L29-L53) | .py | doc: Lightweight metadata for the unified ``sglang.kernels`` namespace. defines: KernelBackend, DeviceType, PlatformInfo, CapabilityRequirement, capabilities_satisfied, KernelSpec |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
