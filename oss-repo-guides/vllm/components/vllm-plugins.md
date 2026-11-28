# Vllm / Plugins

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `vllm/plugins` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/plugins/__init__.py#L36`](../../../../OSS/vllm/vllm/plugins/__init__.py#L36) | Load plugins registered under the given entry point group. **Symbols:** `load_plugins_by_group` (L36), `load_general_plugins` (L77), `load_endpoint_plugins` (L93). |
| [`vllm/plugins/endpoint_plugins/__init__.py`](../../../../OSS/vllm/vllm/plugins/endpoint_plugins/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/plugins/endpoint_plugins/interface.py#L50`](../../../../OSS/vllm/vllm/plugins/endpoint_plugins/interface.py#L50) | Contract for `vllm.endpoint_plugins` entry points. **Symbols:** `EndpointPlugin` (L50), `attach_router` (L69), `init_state` (L78), `attach_endpoint_plugins` (L97), `init_endpoint_plugins_state` (L149). |
| [`vllm/plugins/io_processors/__init__.py#L15`](../../../../OSS/vllm/vllm/plugins/io_processors/__init__.py#L15) | Python implementation module: has_io_processor, get_io_processor. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `has_io_processor` (L15), `get_io_processor` (L32). |
| [`vllm/plugins/io_processors/interface.py#L18`](../../../../OSS/vllm/vllm/plugins/io_processors/interface.py#L18) | Abstract interface for pre/post-processing of engine I/O. **Symbols:** `IOProcessor` (L18), `__init__` (L21), `parse_data` (L26), `merge_sampling_params` (L29), `merge_pooling_params` (L35), `pre_process` (L42), `pre_process_async` (L50), `post_process` (L59). |
| [`vllm/plugins/lora_resolvers/__init__.py`](../../../../OSS/vllm/vllm/plugins/lora_resolvers/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/plugins/lora_resolvers/filesystem_resolver.py#L11`](../../../../OSS/vllm/vllm/plugins/lora_resolvers/filesystem_resolver.py#L11) | Register the filesystem LoRA Resolver with vLLM. **Symbols:** `FilesystemResolver` (L11), `__init__` (L12), `resolve_lora` (L15), `_get_lora_req_from_path` (L24), `register_filesystem_resolver` (L49). |
| [`vllm/plugins/lora_resolvers/hf_hub_resolver.py#L16`](../../../../OSS/vllm/vllm/plugins/lora_resolvers/hf_hub_resolver.py#L16) | Register the Hf hub LoRA Resolver with vLLM. **Symbols:** `HfHubResolver` (L16), `__init__` (L17), `resolve_lora` (L29), `_resolve_repo` (L62), `_resolve_repo_subpath` (L80), `_get_adapter_dirs` (L108), `register_hf_hub_resolver` (L129). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 8 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
