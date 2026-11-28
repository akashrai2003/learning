# Llama Plugin Llm Generation

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 1

## Responsibility and boundaries

The LLM implementation translates common inputs into llama.cpp model/context setup, prompt processing, decode, sampling, callbacks, cache operations, and cleanup.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/plugins/llama_cpp/src/llm.cpp:L32-L52`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L32-L52) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/plugins/llama_cpp/src/llm.cpp:L32-L52`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L32-L52) | Declarations: int32_t LlamaLlm::create(const geniex_LlmCreateInput* input) { (L34); int32_t LlamaLlm::reset() { (L148); int32_t LlamaLlm::save_kv_cache(const geniex_KvCacheSaveInput* input, geniex_KvCacheSave (L161); int32_t LlamaLlm::load_kv_cache(const geniex_KvCacheLoadInput* input, geniex_KvCacheLoad (L165); int32_t LlamaLlm::apply_chat_template( (L186); int32_t LlamaLlm::generate(const geniex_LlmGenerateInput* input, geniex_LlmGenerateOutpu (L252); … 8 more |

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
- [Week 17: Lifecycle, sustained performance and resource policies](../../../originals/edge-inference-roadmap/weeks/week-17.md)

### Combined weekly plans
- [Week 30: Android NDK, JNI and native execution](../../../weeks/week-30.md)
- [Week 31: Edge lifecycle, sustained load and optional accelerator survey](../../../weeks/week-31.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
