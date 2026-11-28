# Python package: test/cuda graph lifetime

**Scope:** python/sglang/test/cuda_graph_lifetime · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/cuda_graph_lifetime/__init__.py](../../../../OSS/sglang/python/sglang/test/cuda_graph_lifetime/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/cuda_graph_lifetime/__main__.py :L1-L3](../../../../OSS/sglang/python/sglang/test/cuda_graph_lifetime/__main__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/cuda_graph_lifetime/classifier.py :L54-L78](../../../../OSS/sglang/python/sglang/test/cuda_graph_lifetime/classifier.py#L54-L78) | .py | doc: Classify the device pointers a captured CUDA graph bakes in against the defines: InspectionError, _check, _kernel_name, _words, _kernel_node_operands, _is_device_memory, _graph_operand… |
| [python/sglang/test/cuda_graph_lifetime/harness.py :L76-L100](../../../../OSS/sglang/python/sglang/test/cuda_graph_lifetime/harness.py#L76-L100) | .py | doc: Validate a serving command's CUDA graphs: lifetime, numerics, coverage. defines: ServingCommand, _options, _int_option, _option_values, _free_port, Server, Request, build_sweep … |
| [python/sglang/test/cuda_graph_lifetime/inject/sitecustomize.py :L18-L42](../../../../OSS/sglang/python/sglang/test/cuda_graph_lifetime/inject/sitecustomize.py#L18-L42) | .py | doc: Injected into every process of a serving command through PYTHONPATH. defines: _chain_previous_sitecustomize, _PostImportHook, _WrappedLoader |
| [python/sglang/test/cuda_graph_lifetime/tracer.py :L71-L95](../../../../OSS/sglang/python/sglang/test/cuda_graph_lifetime/tracer.py#L71-L95) | .py | doc: Trace captured graph operands against PyTorch allocation lifetimes. defines: _Record, _current_device_index, _parallel_identity, _device_identity, _source_identity, LifetimeTracer, get… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
