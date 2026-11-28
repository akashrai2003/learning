# Scripts Snapdragon

This build/automation module orchestrates compilation, validation, packaging, or release. Trace environment assumptions through workflows/scripts into CMake targets and test commands.

**Scope:** 16 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Repository Root And Governance](repository-root-and-governance.md), [Docs Root](docs-root.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [scripts/snapdragon/adb/llama-cli.farf:L1](../../../../OSS/llama.cpp/scripts/snapdragon/adb/llama-cli.farf#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/adb/llama-cli.farf#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [scripts/snapdragon/build.py:L23](../../../../OSS/llama.cpp/scripts/snapdragon/build.py#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/build.py#L23) — Defines or implements parse_target at L23, default_target_dir at L45.
- [ ] [scripts/snapdragon/ggml-hexagon-align-macros.py:L30](../../../../OSS/llama.cpp/scripts/snapdragon/ggml-hexagon-align-macros.py#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/ggml-hexagon-align-macros.py#L30) — Defines or implements MacroLine at L30, MacroDef at L38.
- [ ] [scripts/snapdragon/ggml-hexagon-inspect.py:L56](../../../../OSS/llama.cpp/scripts/snapdragon/ggml-hexagon-inspect.py#L56) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/ggml-hexagon-inspect.py#L56) — Defines or implements InsnInfo at L56, LoopStats at L67.
- [ ] [scripts/snapdragon/ggml-hexagon-profile.py:L40](../../../../OSS/llama.cpp/scripts/snapdragon/ggml-hexagon-profile.py#L40) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/ggml-hexagon-profile.py#L40) — Defines or implements extract_device at L40, device_matches at L47.
- [ ] [scripts/snapdragon/ggml-hexagon-trace.py:L27](../../../../OSS/llama.cpp/scripts/snapdragon/ggml-hexagon-trace.py#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/ggml-hexagon-trace.py#L27) — Defines or implements extract_device at L27, device_matches at L34.
- [ ] [scripts/snapdragon/qdc/requirements.txt:L1](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/requirements.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/requirements.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [scripts/snapdragon/qdc/run_qdc_jobs.py:L15](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/run_qdc_jobs.py#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/run_qdc_jobs.py#L15) — Defines or implements BASH at L15, configure_logging at L62.
- [ ] [scripts/snapdragon/qdc/tests/conftest.py:L12](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/tests/conftest.py#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/tests/conftest.py#L12) — Defines or implements driver at L12, pytest_sessionfinish at L16.
- [ ] [scripts/snapdragon/qdc/tests/linux/run_linux.sh:L57](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/tests/linux/run_linux.sh#L57) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/tests/linux/run_linux.sh#L57) — Defines or implements xml_open at L57, xml_close at L65.
- [ ] [scripts/snapdragon/qdc/tests/run_backend_ops_posix.py:L23](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/tests/run_backend_ops_posix.py#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/tests/run_backend_ops_posix.py#L23) — Defines or implements install at L23, push_bundle_if_needed at L24.
- [ ] [scripts/snapdragon/qdc/tests/run_bench_tests_posix.py:L10](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/tests/run_bench_tests_posix.py#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/tests/run_bench_tests_posix.py#L10) — Defines or implements file at L10, install at L33.
- [ ] [scripts/snapdragon/qdc/tests/utils.py:L42](../../../../OSS/llama.cpp/scripts/snapdragon/qdc/tests/utils.py#L42) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/qdc/tests/utils.py#L42) — Defines or implements write_qdc_log at L42, ensure_bundle at L62.
- [ ] [scripts/snapdragon/run.py:L64](../../../../OSS/llama.cpp/scripts/snapdragon/run.py#L64) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/run.py#L64) — Defines or implements parse_target at L64, shlex_join at L86.
- [ ] [scripts/snapdragon/sdk.py:L25](../../../../OSS/llama.cpp/scripts/snapdragon/sdk.py#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/sdk.py#L25) — Defines or implements is_valid_sdk at L25, get_hexagon_tools_dir at L29.
- [ ] [scripts/snapdragon/setup-sdk.py:L27](../../../../OSS/llama.cpp/scripts/snapdragon/setup-sdk.py#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/scripts/snapdragon/setup-sdk.py#L27) — Defines or implements get_sdk_releases at L27, list_sdk_releases at L56.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
