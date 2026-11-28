# Android Kotlin Public Wrappers

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 7

## Responsibility and boundaries

Android Kotlin Public Wrappers groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt:L8-L28`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt#L8-L28) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt:L8-L28`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt#L8-L28) | Declarations: class GenieXSdk private constructor() { (L10); interface InitCallback { (L12); fun onSuccess() (L13); fun onFailure(reason: String) (L14); fun init(context: Context, callback: InitCallback? = null) { (L55); fun getInstance() = instance ?: synchronized(this) { (L116) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/LlmWrapper.kt:L19-L39`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/LlmWrapper.kt#L19-L39) | Declarations: class LlmWrapper private constructor( (L21); fun builder() = Builder() (L33); class Builder { (L36); fun llmCreateInput(llmCreateInput: LlmCreateInput) = (L40); fun dispatcher(dispatcher: CoroutineDispatcher) = apply { this.dispatcher = dispatcher } (L43); suspend fun build(): Result<LlmWrapper> = withContext(dispatcher) { (L46); … 5 more |
| [`bindings/android/app/src/main/java/com/geniex/sdk/ModelManagerWrapper.kt:L22-L42`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/ModelManagerWrapper.kt#L22-L42) | Declarations: object ModelManagerWrapper { (L24); suspend fun init(dataDir: String): Result<Unit> = withContext(Dispatchers.IO) { (L38); fun pullFlow(input: ModelPullInput): Flow<PullEvent> = callbackFlow { (L60); suspend fun list(): List<String> = withContext(Dispatchers.IO) { (L91); suspend fun getPaths(modelName: String): ModelPaths? = withContext(Dispatchers.IO) { (L95); suspend fun remove(modelName: String): Int = withContext(Dispatchers.IO) { (L99); … 10 more |
| [`bindings/android/app/src/main/java/com/geniex/sdk/VlmWrapper.kt:L18-L38`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/VlmWrapper.kt#L18-L38) | Declarations: class VlmWrapper (L20); fun builder() = Builder() (L31); class Builder { (L45); fun vlmCreateInput(vlmCreateInput: VlmCreateInput) = (L50); fun dispatcher(dispatcher: CoroutineDispatcher) = apply { this.dispatcher = dispatcher } (L54); suspend fun build(): Result<VlmWrapper> = (L64); … 6 more |
| [`bindings/android/app/src/main/java/com/geniex/sdk/jni/LLm.kt:L8-L28`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/jni/LLm.kt#L8-L28) | Declarations: internal class Llm { (L10) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/jni/ModelManager.kt:L14-L34`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/jni/ModelManager.kt#L14-L34) | Declarations: internal class ModelManager { (L16) |
| [`bindings/android/app/src/main/java/com/geniex/sdk/jni/Vlm.kt:L9-L29`](../../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/jni/Vlm.kt#L9-L29) | Declarations: internal class Vlm { (L11) |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
