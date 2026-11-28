# Android Kotlin Data Contracts

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 29

## Responsibility and boundaries

Android Kotlin Data Contracts groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt:L1-L12`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt#L1-L12) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt:L1-L12`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt#L1-L12) | Declarations: data class ChatMessage( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatTemplateGrammar.kt:L5-L14`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatTemplateGrammar.kt#L5-L14) | Declarations: data class ChatTemplateGrammar( (L7) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChipsetInfo.kt:L2-L7`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChipsetInfo.kt#L2-L7) | Declarations: data class ChipsetInfo( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/CreateInputBase.kt:L1-L15`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/CreateInputBase.kt#L1-L15) | Declarations: interface CreateInputBase : InputPluginBase { (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/FileProgress.kt:L2-L8`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/FileProgress.kt#L2-L8) | Declarations: data class FileProgress( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/GenerationConfig.kt:L1-L17`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/GenerationConfig.kt#L1-L17) | Declarations: data class GenerationConfig( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/GrammarTrigger.kt:L5-L11`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/GrammarTrigger.kt#L5-L11) | Declarations: data class GrammarTrigger( (L7) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/HubModel.kt:L5-L11`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/HubModel.kt#L5-L11) | Declarations: data class HubModel( (L7) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/HubSource.kt:L6-L16`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/HubSource.kt#L6-L16) | Declarations: enum class HubSource(val value: Int) { (L8) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/InputPluginBase.kt:L1-L21`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/InputPluginBase.kt#L1-L21) | Declarations: interface InputPluginBase { (L3); enum class ComputeUnitValue(val value: String?) { (L33); enum class RuntimeIdValue(val value: String?) { (L47) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LLMTokenCallback.kt:L1-L6`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LLMTokenCallback.kt#L1-L6) | Declarations: interface LLMTokenCallback { (L3); fun onToken(token: String): Boolean (L4); fun onComplete(result: LlmGenerateResult) {} (L5) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmApplyChatTemplateOutput.kt:L2-L7`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmApplyChatTemplateOutput.kt#L2-L7) | Declarations: data class LlmApplyChatTemplateOutput @JvmOverloads constructor( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmCreateInput.kt:L1-L18`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmCreateInput.kt#L1-L18) | Declarations: data class LlmCreateInput( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmGenerateResult.kt:L1-L6`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmGenerateResult.kt#L1-L6) | Declarations: data class LlmGenerateResult( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmStreamResult.kt:L1-L7`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmStreamResult.kt#L1-L7) | Declarations: sealed class LlmStreamResult { (L3); data class Token(val text: String) : LlmStreamResult() (L4); data class Completed(val profile: ProfilingData) : LlmStreamResult() (L5); data class Error(val throwable: Throwable) : LlmStreamResult() (L6) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelConfig.kt:L4-L24`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelConfig.kt#L4-L24) | Declarations: data class ModelConfig( (L6) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelDetail.kt:L2-L11`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelDetail.kt#L2-L11) | Declarations: data class ModelDetail( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPaths.kt:L2-L12`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPaths.kt#L2-L12) | Declarations: data class ModelPaths( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPullInput.kt:L8-L28`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPullInput.kt#L8-L28) | Declarations: data class ModelPullInput( (L10) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelQuery.kt:L2-L9`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelQuery.kt#L2-L9) | Declarations: data class ModelQuery( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelType.kt:L2-L15`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelType.kt#L2-L15) | Declarations: enum class ModelType(val value: Int) { (L4); fun fromValue(v: Int): ModelType? = values().firstOrNull { it.value == v } (L13) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/PrecisionCandidate.kt:L2-L7`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/PrecisionCandidate.kt#L2-L7) | Declarations: data class PrecisionCandidate( (L4) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ProfilingData.kt:L1-L16`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ProfilingData.kt#L1-L16) | Declarations: data class ProfilingData( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/SamplerConfig.kt:L8-L28`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/SamplerConfig.kt#L8-L28) | Declarations: data class SamplerConfig( (L10) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ToolCall.kt:L9-L15`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ToolCall.kt#L9-L15) | Declarations: data class ToolCall( (L11) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCapabilities.kt:L1-L6`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCapabilities.kt#L1-L6) | Declarations: data class VlmCapabilities( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmChatMessage.kt:L1-L12`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmChatMessage.kt#L1-L12) | Declarations: data class VlmChatMessage( (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmContent.kt:L1-L3`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmContent.kt#L1-L3) | Declarations: data class VlmContent(val type: String?, val text: String?) (L3) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCreateInput.kt:L1-L17`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCreateInput.kt#L1-L17) | Declarations: data class VlmCreateInput( (L3) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
