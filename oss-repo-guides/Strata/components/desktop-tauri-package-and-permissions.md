# Desktop tauri package and permissions

**Repository snapshot:** [`4560d0379348`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/README.md) · Strata 4560d03 · 17 assigned tracked paths.

## Responsibility and call path

This guide groups the tracked files that implement or describe **desktop tauri package and permissions**. Read the production entry points and their contracts first; use the inventory below to expand into every assigned file.

Start with the file that owns the external boundary or module entry, then compare interface/header definitions with implementations and nearby tests. The ledger links to selected definitions at the pinned checkout so you can navigate from concept to code.

**File mix:** .json: 9, .bmp: 2, [no extension]: 1, .lock: 1, .toml: 1, .rs: 1, .plist: 1. File membership is exact; the short role notes are navigation aids generated from path, file type, and visible declarations. They do not claim every line or data byte was read.

## Reading sequence

1. Read the highest-level entry file below and note its boundary.
2. Read interfaces and policy headers before implementation details.
3. Follow the listed symbols into callers and the test/probe guides linked from the [component index](INDEX.md).
4. Check release/user-facing claims against the [repo’s architecture reference](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/HOW_IT_WORKS.md) and [technical details](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/docs/DETAILS.md); the source tree can be newer than a doc summary.

## Component file-by-file map

The first path link opens the local `Desktop/OSS/Strata` checkout. The adjacent line link is pinned to `4560d0379348` on GitHub and points at a primary declaration or heading; inspect surrounding code and callers for full behavior. Binary/non-text paths open without a line fragment.

| Tracked path | What it owns / where to begin | Key code or content line |
|---|---|---|
| [`app/desktop/src-tauri/.gitignore`](../../../../OSS/Strata/app/desktop/src-tauri/.gitignore#L1-L2) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L2`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/.gitignore#L1-L2) |
| [`app/desktop/src-tauri/Cargo.lock`](../../../../OSS/Strata/app/desktop/src-tauri/Cargo.lock#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/Cargo.lock#L1-L11) |
| [`app/desktop/src-tauri/Cargo.toml`](../../../../OSS/Strata/app/desktop/src-tauri/Cargo.toml#L9-L19) | Configuration/build metadata for Cargo. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L9–L19`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/Cargo.toml#L9-L19) |
| [`app/desktop/src-tauri/build.rs`](../../../../OSS/Strata/app/desktop/src-tauri/build.rs#L1-L3) | Native implementation for build. The linked type or function is the nearest map into the file; follow its callers and paired tests. Key declarations: main. | [`L1–L3`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/build.rs#L1-L3) |
| [`app/desktop/src-tauri/entitlements.plist`](../../../../OSS/Strata/app/desktop/src-tauri/entitlements.plist#L1-L11) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/entitlements.plist#L1-L11) |
| [`app/desktop/src-tauri/gen/schemas/acl-manifests.json`](../../../../OSS/Strata/app/desktop/src-tauri/gen/schemas/acl-manifests.json#L1) | Configuration/build metadata for acl manifests. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/gen/schemas/acl-manifests.json#L1) |
| [`app/desktop/src-tauri/gen/schemas/capabilities.json`](../../../../OSS/Strata/app/desktop/src-tauri/gen/schemas/capabilities.json#L1) | Configuration/build metadata for capabilities. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L1`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/gen/schemas/capabilities.json#L1) |
| [`app/desktop/src-tauri/gen/schemas/desktop-schema.json`](../../../../OSS/Strata/app/desktop/src-tauri/gen/schemas/desktop-schema.json#L1-L11) | Configuration/build metadata for desktop schema. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/gen/schemas/desktop-schema.json#L1-L11) |
| [`app/desktop/src-tauri/gen/schemas/macOS-schema.json`](../../../../OSS/Strata/app/desktop/src-tauri/gen/schemas/macOS-schema.json#L1-L11) | Configuration/build metadata for mac OS schema. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/gen/schemas/macOS-schema.json#L1-L11) |
| [`app/desktop/src-tauri/gen/schemas/windows-schema.json`](../../../../OSS/Strata/app/desktop/src-tauri/gen/schemas/windows-schema.json#L1-L11) | Configuration/build metadata for windows schema. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/gen/schemas/windows-schema.json#L1-L11) |
| [`app/desktop/src-tauri/nsis/header.bmp`](../../../../OSS/Strata/app/desktop/src-tauri/nsis/header.bmp) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`app/desktop/src-tauri/nsis/installer.nsi`](../../../../OSS/Strata/app/desktop/src-tauri/nsis/installer.nsi#L97-L107) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | [`L97–L107`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/nsis/installer.nsi#L97-L107) |
| [`app/desktop/src-tauri/nsis/sidebar.bmp`](../../../../OSS/Strata/app/desktop/src-tauri/nsis/sidebar.bmp) | Non-source payload or binary artifact. The tracked path and owning directory are its reliable guide; inspect format/provenance before interpreting bytes as executable code. | — |
| [`app/desktop/src-tauri/tauri.conf.json`](../../../../OSS/Strata/app/desktop/src-tauri/tauri.conf.json#L1-L11) | Configuration/build metadata for tauri conf. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L11`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/tauri.conf.json#L1-L11) |
| [`app/desktop/src-tauri/tauri.release.conf.json`](../../../../OSS/Strata/app/desktop/src-tauri/tauri.release.conf.json#L1-L5) | Configuration/build metadata for tauri release conf. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L5`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/tauri.release.conf.json#L1-L5) |
| [`app/desktop/src-tauri/tauri.tester.conf.json`](../../../../OSS/Strata/app/desktop/src-tauri/tauri.tester.conf.json#L1-L7) | Configuration/build metadata for tauri tester conf. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L7`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/tauri.tester.conf.json#L1-L7) |
| [`app/desktop/src-tauri/tauri.update.conf.json`](../../../../OSS/Strata/app/desktop/src-tauri/tauri.update.conf.json#L1-L7) | Configuration/build metadata for tauri update conf. The key/value structure controls selection or packaging; trace each important key to its reader. | [`L1–L7`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/app/desktop/src-tauri/tauri.update.conf.json#L1-L7) |

## Study exercise

Choose a representative item from this component and write down its owner, callers, data contract, failure/fallback behavior, and the nearest check in this repository. Keep observed behavior separate from inference.

## Tests, builds, and contribution practice

- Use the nearby test, parity, benchmark, or fixture pages linked from `INDEX.md` to locate evidence. Read test names and assertions before relying on a test as a contract.
- Do not run a build or project test as part of this guide work. For a real code contribution, follow [`AGENTS.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/AGENTS.md) and [`CONTRIBUTING.md`](https://github.com/Niko1221/Strata/blob/4560d03793482ef367294cfbd86a4df8d5679e72/.github/CONTRIBUTING.md), including the backend build requirements and evidence rules.
- A static walkthrough can explain the control flow; it cannot establish GPU correctness, compatibility, or a performance improvement.
