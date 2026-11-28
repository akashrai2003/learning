# Llama Plugin Vlm Generation

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 1

## Responsibility and boundaries

The VLM path adds modality-specific preprocessing, template handling, payload ownership, and multimodal generation.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/plugins/llama_cpp/src/vlm.cpp:L44-L64`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/vlm.cpp#L44-L64) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/plugins/llama_cpp/src/vlm.cpp:L44-L64`](../../../../OSS/GenieX/sdk/plugins/llama_cpp/src/vlm.cpp#L44-L64) | Declarations: int32_t LlamaVlm::create(const geniex_VlmCreateInput* input) { (L46); int32_t LlamaVlm::get_capabilities(geniex_VlmCapabilities* output) { (L176); int32_t LlamaVlm::decide(const geniex_DecideInput* input, geniex_DecideOutput* output) { (L183); struct ResetGuard { (L190); struct ResetGuard { (L203); int32_t LlamaVlm::reset() { (L370); … 4 more |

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
