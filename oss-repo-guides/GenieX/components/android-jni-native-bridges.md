# Android Jni Native Bridges

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 12

## Responsibility and boundaries

JNI bridges convert Kotlin values, handles, and callbacks to/from the C ABI; track string ownership and thread attachment.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/android/app/src/main/cpp/CMakeLists.txt:L1-L14`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/CMakeLists.txt#L1-L14) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/android/app/src/main/cpp/CMakeLists.txt:L1-L14`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/CMakeLists.txt#L1-L14) | .txt file, 14 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/android_utils.cpp:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/android_utils.cpp#L1-L19) | .cpp file, 236 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/android_utils.h:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/android_utils.h#L1-L19) | .h file, 46 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/geniex_sdk.cpp:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/geniex_sdk.cpp#L1-L19) | .cpp file, 105 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/jni_cb.cpp:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/jni_cb.cpp#L1-L19) | .cpp file, 151 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/jni_cb.h:L7-L24`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/jni_cb.h#L7-L24) | Declarations: struct JavaCallbackCtx { (L9) |
| [`bindings/android/app/src/main/cpp/jniutils.cpp:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/jniutils.cpp#L1-L19) | .cpp file, 1163 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/jniutils.h:L13-L33`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/jniutils.h#L13-L33) | Declarations: struct GenerationConfigStorage { (L15); struct ResolvedDevice { (L46) |
| [`bindings/android/app/src/main/cpp/llm_bridge_jni.cpp:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/llm_bridge_jni.cpp#L1-L19) | .cpp file, 283 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/model_manager_jni.cpp:L67-L87`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/model_manager_jni.cpp#L67-L87) | Declarations: struct ProgressCtx { (L69) |
| [`bindings/android/app/src/main/cpp/qnn/CMakeLists.txt:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/qnn/CMakeLists.txt#L1-L19) | .txt file, 36 lines; inspect its callers and package contract. |
| [`bindings/android/app/src/main/cpp/vlm_bridge_jni.cpp:L1-L19`](../../../../OSS/GenieX/bindings/android/app/src/main/cpp/vlm_bridge_jni.cpp#L1-L19) | .cpp file, 313 lines; inspect its callers and package contract. |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
