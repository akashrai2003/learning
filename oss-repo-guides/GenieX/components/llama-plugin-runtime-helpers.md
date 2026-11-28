# Llama Plugin Runtime Helpers

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 8

## Responsibility and boundaries

Llama Plugin Runtime Helpers groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/plugins/llama_cpp/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/CMakeLists.txt#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/plugins/llama_cpp/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/CMakeLists.txt#L1-L19) | .txt file, 107 lines; inspect its callers and package contract. |
| [`sdk/plugins/llama_cpp/src/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/CMakeLists.txt#L1-L19) | .txt file, 33 lines; inspect its callers and package contract. |
| [`sdk/plugins/llama_cpp/src/decision.cpp:L29-L49`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/decision.cpp#L29-L49) | Declarations: struct Option { (L31); struct Question { (L36); throw std::invalid_argument("decision questions require a type, instructions, and option (L60); throw std::invalid_argument("unsupported decision question type"); (L66); throw std::invalid_argument("decision options require valid keys"); (L73); throw std::invalid_argument("noul questions require false and true options"); (L83); … 1 more |
| [`sdk/plugins/llama_cpp/src/htp_session.cpp:L58-L71`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/htp_session.cpp#L58-L71) | Declarations: void SessionGuard::mark_htp() { (L60); void SessionGuard::release_ref() { (L66) |
| [`sdk/plugins/llama_cpp/src/liquid-decision.cpp:L34-L54`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/liquid-decision.cpp#L34-L54) | Declarations: throw std::invalid_argument("invalid Liquid calibration metadata: " + key); (L36); throw std::invalid_argument("invalid Liquid calibration metadata: " + key); (L41); throw std::invalid_argument("Liquid supports at most 255 choices and 2 to 10 score level (L196); throw std::invalid_argument("invalid Liquid readout shape or temperature"); (L307) |
| [`sdk/plugins/llama_cpp/src/params.cpp:L26-L46`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/params.cpp#L26-L46) | Declarations: enum class Platform { Linux, Windows, Android }; (L28); throw std::invalid_argument("Cannot specify grammar with tools"); (L258); throw std::invalid_argument("invalid chat-template grammar"); (L262); throw std::invalid_argument("invalid chat-template grammar metadata"); (L267); throw std::invalid_argument("invalid chat-template grammar trigger type"); (L292); return env && std::strcmp(env, kIq9HexagonDevices) == 0; (L446); … 1 more |
| [`sdk/plugins/llama_cpp/src/profiler.cpp:L23-L43`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/profiler.cpp#L23-L43) | Declarations: void Profiler::start() { start_time = clock::now(); } (L25); void Profiler::media_start() { media_start_time = clock::now(); } (L27); void Profiler::media_end() { (L29); void Profiler::prompt_start() { prompt_start_time = clock::now(); } (L36); void Profiler::prompt_end() { (L38); void Profiler::decode_start() { decode_start_time = clock::now(); } (L45); … 11 more |
| [`sdk/plugins/llama_cpp/src/threadpool.cpp:L19-L39`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/threadpool.cpp#L19-L39) | Declarations: int32_t Threadpools::attach(llama_context* ctx, ggml_threadpool_params main, ggml_thread (L21) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
