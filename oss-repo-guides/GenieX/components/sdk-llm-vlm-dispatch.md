# Sdk Llm Vlm Dispatch

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 2

## Responsibility and boundaries

These C ABI functions validate handles, select ILlm/IVlm objects, translate exceptions to stable errors, and wrap shared callback/profile behavior around backends.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/src/llm.cpp:L1-L19`](../../../../OSS/GenieX/sdk/src/llm.cpp#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/src/llm.cpp:L1-L19`](../../../../OSS/GenieX/sdk/src/llm.cpp#L1-L19) | .cpp file, 268 lines; inspect its callers and package contract. |
| [`sdk/src/vlm.cpp:L1-L19`](../../../../OSS/GenieX/sdk/src/vlm.cpp#L1-L19) | .cpp file, 156 lines; inspect its callers and package contract. |

## Request dispatch and ownership

The SDK dispatch layer is deliberately small: it selects an `ILlm` or `IVlm` implementation, keeps the public handle opaque, and normalizes behavior shared by the plugins. Follow [`Registry::scan_plugins`](../../../../OSS/GenieX/sdk/src/registry.cpp#L142-L200) first: plugin libraries are discovered from `GENIEX_PLUGIN_PATH`, each library exports a plugin ID and factory, and the registry keeps a factory for that ID. Then follow [`geniex_llm_create`](../../../../OSS/GenieX/sdk/src/llm.cpp#L19-L42). It requests the `ILlm` implementation for `input->plugin_id`, invokes backend `create`, deletes the backend if initialization returns an error, and exposes its pointer through the opaque `geniex_LLM*` only after success. The public handle is therefore a backend object pointer behind a C type; it is not a separately allocated wrapper.

Every later LLM entry point casts that handle back to `ILlm*` and delegates. [`ILlm`](../../../../OSS/GenieX/sdk/include/plugin/ILlm.h#L10-L52) makes required operations pure virtual while newer capabilities such as model metadata, raw logits, and decision scoring default to `PARAM_NOT_SUPPORTED`. That default preserves compatibility for a plugin that does not implement an optional capability. A caller must check the returned status before using optional output.

The handle owns the backend lifetime. [`geniex_llm_destroy`](../../../../OSS/GenieX/sdk/src/llm.cpp#L44-L56) deletes it, so the caller must destroy each successfully created handle once and must not reuse it afterwards. Creation error paths delete a partially initialized backend before returning. The public boundary catches C++ exceptions and translates them to stable error codes; plugins must return normal status values for expected failures, and exceptions must not escape into C callers.

## Shared generation behavior

[`geniex_llm_generate`](../../../../OSS/GenieX/sdk/src/llm.cpp#L123-L164) adds two behaviors around the plugin call. When a token callback exists, it substitutes a UTF-8 wrapper that holds incomplete byte sequences until they form valid UTF-8, then flushes any remaining bytes after generation. This protects callback consumers from arbitrary token-byte boundaries. After either the callback or non-callback path returns, the SDK derives aggregate profile fields from the backend profile. The wrapper and copied callback context live on the stack for the duration of the synchronous backend call; a plugin must not retain them for later asynchronous use.

[`geniex_llm_forward_logits`](../../../../OSS/GenieX/sdk/src/llm.cpp#L186-L245) centralizes top-N reduction so plugins can return full-vocabulary logits. `top_n == 0` leaves the full row intact; a positive value selects up to `min(top_n, vocab_size)` entries per row and adds token IDs. The implementation performs a repeated maximum scan per selected value, so its work grows with rows × vocabulary × selected count. It frees the plugin's original logits allocation and replaces it with new SDK-allocated buffers. Read the ownership comments in [`geniex.h`](../../../../OSS/GenieX/sdk/include/geniex.h#L804-L842) before changing this path: the consumer must release both returned buffers with `geniex_free`, including error handling after a successful call.

VLM dispatch is parallel but not identical. [`vlm.cpp`](../../../../OSS/GenieX/sdk/src/vlm.cpp#L16-L40) resolves `IVlm`; its `decide`, capability-query, template, and generation methods then delegate through that interface. Compare [`geniex_vlm_generate`](../../../../OSS/GenieX/sdk/src/vlm.cpp#L114-L153) with the LLM callback wrapper and check which semantics are shared versus backend-owned. Device alias policy is another shared SDK concern: [`geniex_resolve_device`](../../../../OSS/GenieX/sdk/src/device.cpp#L88-L159) maps aliases to plugin-specific device IDs, forces QAIRT onto NPU with a warning for incompatible choices, and lets llama.cpp receive explicit HTP device lists.

## Guided trace

For a concrete call, start with [`LlamaLlm::create`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L34-L105) to see the backend validate model input, classify the selected device, build model/context parameters, and load model then context. Continue at [`LlamaLlm::generate`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L252-L330) and trace the input alternatives (UTF-8, token IDs, embeddings), validation, tokenization, and prompt-prefix state. Compare the same interface against the QAIRT component page rather than assuming both plugins share model formats or execution details.

Before changing dispatch, answer: which layer owns device policy, callback decoding, profile aggregation, and output allocation? Which behaviors are mandatory in `ILlm`, and which are optional? A useful contribution-sized exercise is to trace one status code from plugin return through C ABI, Python `_check`, and the caller's exception or output path.

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 22: Capstone: memory management, quality and optional multimodality](../../../originals/edge-inference-roadmap/weeks/week-22.md)

### Combined weekly plans
- [Week 31: Edge lifecycle, sustained load and optional accelerator survey](../../../weeks/week-31.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
