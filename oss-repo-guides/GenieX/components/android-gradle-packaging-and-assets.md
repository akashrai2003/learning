# Android Gradle Packaging And Assets

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 14

## Responsibility and boundaries

Android Gradle Packaging And Assets groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/android/.gitignore:L1-L19`](../../../../OSS/GenieX/bindings/android/.gitignore#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/android/.gitignore:L1-L19`](../../../../OSS/GenieX/bindings/android/.gitignore#L1-L19) | extensionless file, 83 lines; inspect its callers and package contract. |
| [`bindings/android/README.md:L1-L19`](../../../../OSS/GenieX/bindings/android/README.md#L1-L19) | Sections: L1 Android JNI Bridge Architecture; L3 Overview; L33 Component Structure; L37 **LLM (Large Language Model) Example:**; L39 Layer 4: **LlmWrapper.kt** (Public API) |
| [`bindings/android/app/build.gradle.kts:L1-L19`](../../../../OSS/GenieX/bindings/android/app/build.gradle.kts#L1-L19) | Build/config artifact; begins: plugins {; id("com.android.library") |
| [`bindings/android/app/extLibs/arm64-v8a/libomp.so`](../../../../OSS/GenieX/bindings/android/app/extLibs/arm64-v8a/libomp.so) | Binary asset (1229304 bytes); trace its packaging or documentation consumer. |
| [`bindings/android/app/src/main/AndroidManifest.xml:L1-L15`](../../../../OSS/GenieX/bindings/android/app/src/main/AndroidManifest.xml#L1-L15) | Build/config artifact; begins: <?xml version="1.0" encoding="utf-8"?>; <manifest xmlns:android="http://schemas.android.com/apk/res/android"> |
| [`bindings/android/build.gradle.kts:L1-L5`](../../../../OSS/GenieX/bindings/android/build.gradle.kts#L1-L5) | Build/config artifact; begins: // Top-level build file where you can add configuration options common to all sub-projects/modules.; plugins { |
| [`bindings/android/gradle.properties:L1-L19`](../../../../OSS/GenieX/bindings/android/gradle.properties#L1-L19) | Build/config artifact; begins: # Project-wide Gradle settings.; # IDE (e.g. Android Studio) users: |
| [`bindings/android/gradle/libs.versions.toml:L1-L19`](../../../../OSS/GenieX/bindings/android/gradle/libs.versions.toml#L1-L19) | Build/config artifact; begins: [versions]; agp = "8.9.0" |
| [`bindings/android/gradle/wrapper/gradle-wrapper.jar`](../../../../OSS/GenieX/bindings/android/gradle/wrapper/gradle-wrapper.jar) | Binary asset (45457 bytes); trace its packaging or documentation consumer. |
| [`bindings/android/gradle/wrapper/gradle-wrapper.properties:L1-L7`](../../../../OSS/GenieX/bindings/android/gradle/wrapper/gradle-wrapper.properties#L1-L7) | Build/config artifact; begins: distributionBase=GRADLE_USER_HOME; distributionPath=wrapper/dists |
| [`bindings/android/gradlew:L1-L19`](../../../../OSS/GenieX/bindings/android/gradlew#L1-L19) | extensionless file, 248 lines; inspect its callers and package contract. |
| [`bindings/android/gradlew.bat:L1-L19`](../../../../OSS/GenieX/bindings/android/gradlew.bat#L1-L19) | Build/config artifact; begins: @rem; @rem Copyright 2015 the original author or authors. |
| [`bindings/android/pom.xml:L1-L19`](../../../../OSS/GenieX/bindings/android/pom.xml#L1-L19) | Build/config artifact; begins: <?xml version="1.0" encoding="UTF-8"?>; <project xmlns="http://maven.apache.org/POM/4.0.0"> |
| [`bindings/android/settings.gradle.kts:L1-L19`](../../../../OSS/GenieX/bindings/android/settings.gradle.kts#L1-L19) | Build/config artifact; begins: pluginManagement {; repositories { |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
