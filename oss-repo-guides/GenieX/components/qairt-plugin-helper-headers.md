# Qairt Plugin Helper Headers

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 8

## Responsibility and boundaries

Qairt Plugin Helper Headers groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/plugins/qairt/include/chat_message_utils.h:L1-L19`](../../../../OSS/GenieX/sdk/plugins/qairt/include/chat_message_utils.h#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/plugins/qairt/include/chat_message_utils.h:L1-L19`](../../../../OSS/GenieX/sdk/plugins/qairt/include/chat_message_utils.h#L1-L19) | .h file, 42 lines; inspect its callers and package contract. |
| [`sdk/plugins/qairt/include/llm.h:L13-L33`](../../../../OSS/GenieX/sdk/plugins/qairt/include/llm.h#L13-L33) | Declarations: class QairtLlm : public ILlm { (L15) |
| [`sdk/plugins/qairt/include/metadata_utils.h:L13-L33`](../../../../OSS/GenieX/sdk/plugins/qairt/include/metadata_utils.h#L13-L33) | Declarations: struct ChatTemplateMetadata { (L15) |
| [`sdk/plugins/qairt/include/path_utils.h:L1-L19`](../../../../OSS/GenieX/sdk/plugins/qairt/include/path_utils.h#L1-L19) | .h file, 48 lines; inspect its callers and package contract. |
| [`sdk/plugins/qairt/include/power_mode_utils.h:L1-L19`](../../../../OSS/GenieX/sdk/plugins/qairt/include/power_mode_utils.h#L1-L19) | .h file, 43 lines; inspect its callers and package contract. |
| [`sdk/plugins/qairt/include/qnn_runtime_utils.h:L32-L52`](../../../../OSS/GenieX/sdk/plugins/qairt/include/qnn_runtime_utils.h#L32-L52) | Declarations: return std::filesystem::path(env_buffer.data()); (L34); return std::filesystem::path(value); (L41); return std::filesystem::path(wide); (L61); return std::filesystem::path(utf8); (L63); throw std::runtime_error(std::string(source) + " path is not a directory: " + qnn_lib_ro (L209); throw std::runtime_error(std::string(source) + " does not contain " + std::string(kQnnBa (L213) |
| [`sdk/plugins/qairt/include/sampler_config_utils.h:L21-L41`](../../../../OSS/GenieX/sdk/plugins/qairt/include/sampler_config_utils.h#L21-L41) | Declarations: struct DefaultSamplerParams { (L23) |
| [`sdk/plugins/qairt/include/vlm.h:L13-L33`](../../../../OSS/GenieX/sdk/plugins/qairt/include/vlm.h#L13-L33) | Declarations: class QairtVlm : public IVlm { (L15) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
