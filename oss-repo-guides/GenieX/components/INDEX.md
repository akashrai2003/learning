# GenieX component index

Pinned revision: [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b). The 609 tracked paths are assigned exactly once across 83 component guides. Each guide includes a path-by-path symbol/heading map and a read ledger.

| Component guide | Files | Coverage range |
|---|---:|---|
| [android-gradle-packaging-and-assets.md](android-gradle-packaging-and-assets.md) | 14 | `bindings/android/.gitignore` … `bindings/android/settings.gradle.kts` |
| [android-jni-native-bridges.md](android-jni-native-bridges.md) | 12 | `bindings/android/app/src/main/cpp/CMakeLists.txt` … `bindings/android/app/src/main/cpp/vlm_bridge_jni.cpp` |
| [android-kotlin-callback-contracts.md](android-kotlin-callback-contracts.md) | 1 | `bindings/android/app/src/main/java/com/geniex/sdk/callback/DownloadProgressCallback.kt` … `bindings/android/app/src/main/java/com/geniex/sdk/callback/DownloadProgressCallback.kt` |
| [android-kotlin-data-contracts.md](android-kotlin-data-contracts.md) | 29 | `bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt` … `bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCreateInput.kt` |
| [android-kotlin-public-wrappers.md](android-kotlin-public-wrappers.md) | 7 | `bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt` … `bindings/android/app/src/main/java/com/geniex/sdk/jni/Vlm.kt` |
| [backend-model-integration-tests.md](backend-model-integration-tests.md) | 2 | `tests/test_llama_cpp.py` … `tests/test_qairt.py` |
| [benchmark-method-and-qdc-pipeline.md](benchmark-method-and-qdc-pipeline.md) | 1 | `notes/bench.md` … `notes/bench.md` |
| [binding-family-sync-tool.md](binding-family-sync-tool.md) | 1 | `bindings/sync_siblings.py` … `bindings/sync_siblings.py` |
| [build-and-cross-compilation.md](build-and-cross-compilation.md) | 1 | `notes/build.md` … `notes/build.md` |
| [chinese-user-documentation.md](chinese-user-documentation.md) | 18 | `docs/cn/get-started/platforms.mdx` … `docs/cn/tutorials/benchmarking.mdx` |
| [cli-build-and-module-metadata.md](cli-build-and-module-metadata.md) | 5 | `cli/BUILD.bazel` … `cli/go.sum` |
| [cli-command-tree-and-inference.md](cli-command-tree-and-inference.md) | 16 | `cli/cmd/geniex/BUILD.bazel` … `cli/cmd/geniex/version.go` |
| [cli-config-and-chipset-policy.md](cli-config-and-chipset-policy.md) | 5 | `cli/internal/config/BUILD.bazel` … `cli/internal/config/config_test.go` |
| [cli-http-downloader.md](cli-http-downloader.md) | 3 | `cli/internal/downloader/BUILD.bazel` … `cli/internal/downloader/http_test.go` |
| [cli-linux-release-packaging.md](cli-linux-release-packaging.md) | 7 | `cli/release/linux/BUILD.bazel` … `cli/release/linux/trixie.yaml` |
| [cli-readline-and-terminal-input.md](cli-readline-and-terminal-input.md) | 9 | `cli/internal/readline/BUILD.bazel` … `cli/internal/readline/terminal_windows.go` |
| [cli-runtime-decision-and-thinking-fsm.md](cli-runtime-decision-and-thinking-fsm.md) | 6 | `cli/internal/decision/BUILD.bazel` … `cli/internal/thinkfsm/thinkfsm_test.go` |
| [cli-state-recording-and-store.md](cli-state-recording-and-store.md) | 8 | `cli/internal/record/BUILD.bazel` … `cli/internal/store/package_test.go` |
| [cli-terminal-rendering.md](cli-terminal-rendering.md) | 5 | `cli/internal/render/BUILD.bazel` … `cli/internal/render/theme_test.go` |
| [cli-terminal-sdk-and-process-common.md](cli-terminal-sdk-and-process-common.md) | 12 | `cli/cmd/geniex/common/BUILD.bazel` … `cli/cmd/geniex/common/util_windows.go` |
| [cli-test-support.md](cli-test-support.md) | 2 | `cli/internal/testutil/BUILD.bazel` … `cli/internal/testutil/capture.go` |
| [cli-windows-release-packaging.md](cli-windows-release-packaging.md) | 5 | `cli/release/windows/BUILD.bazel` … `cli/release/windows/iss_manifest.bzl` |
| [decision-algorithm-tests.md](decision-algorithm-tests.md) | 4 | `tests/decision/CMakeLists.txt` … `tests/decision/test_decision.cpp` |
| [developer-notes.md](developer-notes.md) | 2 | `notes/AI.md` … `notes/README.md` |
| [documentation-site-configuration.md](documentation-site-configuration.md) | 10 | `docs/.gitignore` … `docs/style.css` |
| [documentation-visual-assets.md](documentation-visual-assets.md) | 10 | `docs/Images/FeedBack/thumbs-down.svg` … `docs/Images/server/curl-5.png` |
| [english-user-documentation.md](english-user-documentation.md) | 20 | `docs/en/get-started/platforms.mdx` … `docs/en/tutorials/speculative-decoding-mtp.mdx` |
| [github-ci-and-automation.md](github-ci-and-automation.md) | 34 | `.github/ISSUE_TEMPLATE/bug_report.md` … `.github/workflows/test.yml` |
| [go-cgo-sdk-bindings.md](go-cgo-sdk-bindings.md) | 12 | `bindings/go/BUILD.bazel` … `bindings/go/vlm.go` |
| [http-api-middleware.md](http-api-middleware.md) | 6 | `cli/server/middleware/BUILD.bazel` … `cli/server/middleware/package_test.go` |
| [http-api-openapi-assets.md](http-api-openapi-assets.md) | 16 | `cli/server/docs/BUILD.bazel` … `cli/server/docs/ui/swagger-ui.js` |
| [http-api-protocol-utilities.md](http-api-protocol-utilities.md) | 25 | `cli/server/utils/BUILD.bazel` … `cli/server/utils/toolcall_test.go` |
| [http-api-request-handlers.md](http-api-request-handlers.md) | 24 | `cli/server/handler/BUILD.bazel` … `cli/server/handler/status_test.go` |
| [http-api-service-and-wire-types.md](http-api-service-and-wire-types.md) | 8 | `cli/server/service/BUILD.bazel` … `cli/server/types/response_metadata_test.go` |
| [http-server-bootstrap.md](http-server-bootstrap.md) | 4 | `cli/server/BUILD.bazel` … `cli/server/server_test.go` |
| [llama-plugin-bootstrap-and-backends.md](llama-plugin-bootstrap-and-backends.md) | 1 | `sdk/plugins/llama_cpp/src/plugin.cpp` … `sdk/plugins/llama_cpp/src/plugin.cpp` |
| [llama-plugin-contract-headers.md](llama-plugin-contract-headers.md) | 8 | `sdk/plugins/llama_cpp/include/decision.h` … `sdk/plugins/llama_cpp/include/vlm.h` |
| [llama-plugin-llm-generation.md](llama-plugin-llm-generation.md) | 1 | `sdk/plugins/llama_cpp/src/llm.cpp` … `sdk/plugins/llama_cpp/src/llm.cpp` |
| [llama-plugin-runtime-helpers.md](llama-plugin-runtime-helpers.md) | 8 | `sdk/plugins/llama_cpp/CMakeLists.txt` … `sdk/plugins/llama_cpp/src/threadpool.cpp` |
| [llama-plugin-vlm-generation.md](llama-plugin-vlm-generation.md) | 1 | `sdk/plugins/llama_cpp/src/vlm.cpp` … `sdk/plugins/llama_cpp/src/vlm.cpp` |
| [model-manager-routing-cache-and-transport.md](model-manager-routing-cache-and-transport.md) | 16 | `sdk/model-manager/.gitignore` … `sdk/model-manager/src/transport.rs` |
| [model-manager-rust-c-ffi.md](model-manager-rust-c-ffi.md) | 10 | `sdk/model-manager/src/ffi/chipset.rs` … `sdk/model-manager/src/ffi/types.rs` |
| [model-manager-rust-tests.md](model-manager-rust-tests.md) | 9 | `sdk/model-manager/tests/ai_hub_live.rs` … `sdk/model-manager/tests/pull_resume.rs` |
| [model-manager-transfer-executor.md](model-manager-transfer-executor.md) | 3 | `sdk/model-manager/src/executor/chunk.rs` … `sdk/model-manager/src/executor/resume.rs` |
| [model-manifest-and-model-format-inference.md](model-manifest-and-model-format-inference.md) | 3 | `sdk/model-manager/src/manifest/gguf.rs` … `sdk/model-manager/src/manifest/mod.rs` |
| [model-source-qualcomm-ai-hub.md](model-source-qualcomm-ai-hub.md) | 5 | `sdk/model-manager/src/source/ai_hub/catalog.rs` … `sdk/model-manager/src/source/ai_hub/selector.rs` |
| [model-sources-public-hubs-and-local-files.md](model-sources-public-hubs-and-local-files.md) | 6 | `sdk/model-manager/src/source/dockerhub.rs` … `sdk/model-manager/src/source/zip.rs` |
| [native-sdk-examples.md](native-sdk-examples.md) | 2 | `examples/sdk/power-mode.md` … `examples/sdk/qairt-lib.md` |
| [python-binding-integration-tests.md](python-binding-integration-tests.md) | 6 | `bindings/python/tests/__init__.py` … `bindings/python/tests/test_progress.py` |
| [python-binding-unit-tests.md](python-binding-unit-tests.md) | 11 | `bindings/python/tests/unit/test_chat_template_grammar.py` … `bindings/python/tests/unit/test_streamer.py` |
| [python-ctypes-loader-and-abi.md](python-ctypes-loader-and-abi.md) | 4 | `bindings/python/geniex/_ffi/__init__.py` … `bindings/python/geniex/_ffi/_types.py` |
| [python-generation-config-output-and-streaming.md](python-generation-config-output-and-streaming.md) | 4 | `bindings/python/geniex/generation/__init__.py` … `bindings/python/geniex/generation/streamer.py` |
| [python-llama-backend-wheel.md](python-llama-backend-wheel.md) | 2 | `bindings/python-llama-cpp/.gitignore` … `bindings/python-llama-cpp/setup.py` |
| [python-public-model-and-tokenizer-api.md](python-public-model-and-tokenizer-api.md) | 9 | `bindings/python/geniex/__init__.py` … `bindings/python/geniex/tokenizer.py` |
| [python-qairt-backend-wheel.md](python-qairt-backend-wheel.md) | 2 | `bindings/python-qairt/.gitignore` … `bindings/python-qairt/setup.py` |
| [python-sdk-example.md](python-sdk-example.md) | 1 | `examples/python/windows.ipynb` … `examples/python/windows.ipynb` |
| [python-wheel-build-and-packaging.md](python-wheel-build-and-packaging.md) | 11 | `bindings/python/.gitignore` … `bindings/python/setup.py` |
| [qairt-plugin-bootstrap.md](qairt-plugin-bootstrap.md) | 1 | `sdk/plugins/qairt/src/plugin.cpp` … `sdk/plugins/qairt/src/plugin.cpp` |
| [qairt-plugin-helper-headers.md](qairt-plugin-helper-headers.md) | 8 | `sdk/plugins/qairt/include/chat_message_utils.h` … `sdk/plugins/qairt/include/vlm.h` |
| [qairt-plugin-llm-generation.md](qairt-plugin-llm-generation.md) | 1 | `sdk/plugins/qairt/src/llm.cpp` … `sdk/plugins/qairt/src/llm.cpp` |
| [qairt-plugin-runtime-helpers.md](qairt-plugin-runtime-helpers.md) | 3 | `sdk/plugins/qairt/CMakeLists.txt` … `sdk/plugins/qairt/src/log_filter.cpp` |
| [qairt-plugin-vlm-generation.md](qairt-plugin-vlm-generation.md) | 1 | `sdk/plugins/qairt/src/vlm.cpp` … `sdk/plugins/qairt/src/vlm.cpp` |
| [qdc-device-test-harness.md](qdc-device-test-harness.md) | 7 | `tests/qdc/android/android_deploy.py` … `tests/qdc/windows/run_pytest.ps1` |
| [release-and-versioning.md](release-and-versioning.md) | 1 | `notes/release.md` … `notes/release.md` |
| [repo-workflows-and-contribution-policy.md](repo-workflows-and-contribution-policy.md) | 4 | `.claude/settings.json` … `.claude/skills/release/SKILL.md` |
| [repository-build-scripts.md](repository-build-scripts.md) | 4 | `scripts/BUILD.bazel` … `scripts/runfiles_symlink.bzl` |
| [root-policy-and-build-metadata.md](root-policy-and-build-metadata.md) | 23 | `.bazelignore` … `repolint.json` |
| [runtime-device-and-profiling.md](runtime-device-and-profiling.md) | 1 | `notes/run.md` … `notes/run.md` |
| [sdk-api-tests-and-fixtures.md](sdk-api-tests-and-fixtures.md) | 10 | `tests/README.md` … `tests/test_api.py` |
| [sdk-benchmark-core-and-cli.md](sdk-benchmark-core-and-cli.md) | 10 | `sdk/benchmark/CMakeLists.txt` … `sdk/benchmark/util.c` |
| [sdk-benchmark-qdc-device-runner.md](sdk-benchmark-qdc-device-runner.md) | 11 | `sdk/benchmark/qdc/_qdc.py` … `sdk/benchmark/qdc/windows/run_windows.ps1` |
| [sdk-build-configuration.md](sdk-build-configuration.md) | 10 | `sdk/.gitignore` … `sdk/cmake/arm64-windows-llvm.cmake` |
| [sdk-common-support-headers.md](sdk-common-support-headers.md) | 5 | `sdk/include/image_utils.h` … `sdk/include/utils.h` |
| [sdk-device-resolution.md](sdk-device-resolution.md) | 1 | `sdk/src/device.cpp` … `sdk/src/device.cpp` |
| [sdk-errors-logging-utils-and-version.md](sdk-errors-logging-utils-and-version.md) | 5 | `sdk/src/CMakeLists.txt` … `sdk/src/version.cpp` |
| [sdk-init-and-lifecycle.md](sdk-init-and-lifecycle.md) | 1 | `sdk/src/ml.cpp` … `sdk/src/ml.cpp` |
| [sdk-llm-vlm-dispatch.md](sdk-llm-vlm-dispatch.md) | 2 | `sdk/src/llm.cpp` … `sdk/src/vlm.cpp` |
| [sdk-plugin-build-graph.md](sdk-plugin-build-graph.md) | 1 | `sdk/plugins/CMakeLists.txt` … `sdk/plugins/CMakeLists.txt` |
| [sdk-plugin-interfaces.md](sdk-plugin-interfaces.md) | 3 | `sdk/include/plugin/ILlm.h` … `sdk/include/plugin/Plugin.h` |
| [sdk-plugin-registry-and-loader.md](sdk-plugin-registry-and-loader.md) | 2 | `sdk/include/registry.h` … `sdk/src/registry.cpp` |
| [sdk-public-c-abi.md](sdk-public-c-abi.md) | 2 | `sdk/include/build_config.h` … `sdk/include/geniex.h` |
| [sdk-vendored-header-support.md](sdk-vendored-header-support.md) | 17 | `sdk/include/external/date.h` … `sdk/include/external/json.hpp` |
| [third-party-pins-and-upstream-patches.md](third-party-pins-and-upstream-patches.md) | 8 | `sdk/patches/.gitattributes` … `third-party/llama.cpp` |

## Coverage semantics

Assignments are disjoint. Submodule contents live in separately pinned repositories; generated, binary, vendored and fixture files are labeled with the right reading method. A checklist is complete only after the file itself has been understood.
