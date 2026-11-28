# Llama Plugin Contract Headers

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 8

## Responsibility and boundaries

Llama Plugin Contract Headers groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/plugins/llama_cpp/include/decision.h:L12-L32`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/decision.h#L12-L32) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/plugins/llama_cpp/include/decision.h:L12-L32`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/decision.h#L12-L32) | Declarations: struct DecisionPrepared { (L14) |
| [`sdk/plugins/llama_cpp/include/htp_session.h:L30-L50`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/htp_session.h#L30-L50) | Declarations: class SessionGuard { (L32) |
| [`sdk/plugins/llama_cpp/include/liquid-decision.h:L1-L19`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/liquid-decision.h#L1-L19) | .h file, 19 lines; inspect its callers and package contract. |
| [`sdk/plugins/llama_cpp/include/llm.h:L20-L40`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/llm.h#L20-L40) | Declarations: class LlamaLlm : public ILlm { (L22) |
| [`sdk/plugins/llama_cpp/include/params.h:L21-L41`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/params.h#L21-L41) | Declarations: enum class Device { CPU, GPU, NPU }; (L23); struct Iq9NpuLayout { (L36); enum class OutputReservation { Batch, LastPerSequence }; (L97) |
| [`sdk/plugins/llama_cpp/include/profiler.h:L13-L33`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/profiler.h#L13-L33) | Declarations: enum StopReason { (L15); class Profiler { (L24) |
| [`sdk/plugins/llama_cpp/include/threadpool.h:L6-L26`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/threadpool.h#L6-L26) | Declarations: struct llama_context; (L8); class Threadpools { (L15) |
| [`sdk/plugins/llama_cpp/include/vlm.h:L15-L35`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/include/vlm.h#L15-L35) | Declarations: struct llama_context; (L17); struct llama_model; (L18); struct llama_sampling_context; (L19); class LlamaVlm : public IVlm { (L23) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
