# Component 029: repository root / .ci, .claude, .ctags.d, .devcontainer, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 229 · **Common types:** `.sh` 98, `.bat` 32, `.py` 29, `.txt` 24, `[no extension]` 17, `.patch` 8, `.md` 6, `.cpp` 4

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `.ci/caffe2`, `.ci/docker`, `.ci/docker/almalinux`, `.ci/docker/ci_commit_pins`, `.ci/docker/common`, `.ci/docker/common/patches`, `.ci/docker/java`, `.ci/docker/linter`, `.ci/docker/linter-cuda`, `.ci/docker/manywheel`, `.ci/docker/manywheel/s390_scripts`, `.ci/docker/ubuntu`, `.ci/docker/ubuntu-cross-riscv`, `.ci/docker/ubuntu-rocm`, `.ci/docker/ubuntu-xpu`, `.ci/flash-attention`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Build and repository tooling flow:** Trace the developer or CI entry point to the script/action, then to its configuration, compiler/build invocation, outputs and failure reporting. Build flags and environment assumptions shape which C++/CUDA code is compiled, so follow them into the CMake/Bazel targets and affected test workflow. Treat vendored content, generated files and binary fixtures according to provenance instead of editing them as ordinary handwritten implementation.

**Scope-specific walk:** CI Docker images, test scripts and environment configs determine the compiler/toolchain/dependency context in which code is built. Trace job caller → image definition → setup script → build/test command; a local source change may fail because of this environment contract, so connect with workflow definitions in components 001–002.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [001](../components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md), [002](../components/002-github-workflows.md), [030](../components/030-repository-root-android-binaries-caffe2-cmake.md), [031](../components/031-repository-root-direct-files-agents.md), [032](../components/032-repository-root-functorch-mypy-plugins-scripts-third-party.md), [078](../components/078-tools-direct-files-alerts-amd-build-autograd-more.md), [079](../components/079-tools-stats-test-testing-torchtlx-more.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`.spin/cmds.py` — regenerate_version](<../../../../OSS/pytorch/.spin/cmds.py#L67>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/.spin/cmds.py#L67)
- [`.ci/pytorch/smoke_test/smoke_test.py` — load_json_from_basedir](<../../../../OSS/pytorch/.ci/pytorch/smoke_test/smoke_test.py#L81>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/.ci/pytorch/smoke_test/smoke_test.py#L81)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`.ci/caffe2/README.md`](../../../../OSS/pytorch/.ci/caffe2/README.md) | Documentation: Jenkins; opening: The scripts in this directory are the entrypoint for testing Caffe2. |
| [`.ci/caffe2/common.sh`](../../../../OSS/pytorch/.ci/caffe2/common.sh) | .sh text/data; first record: set -ex |
| [`.ci/caffe2/test.sh`](../../../../OSS/pytorch/.ci/caffe2/test.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/common.sh" |
| [`.ci/docker/README.md`](../../../../OSS/pytorch/.ci/docker/README.md) | Documentation: Docker images for GitHub CI and CD; Docker CI builds; Docker CD builds; Usage; opening: This directory contains everything needed to build the Docker images that are used in our CI. |
| [`.ci/docker/almalinux/Dockerfile`](../../../../OSS/pytorch/.ci/docker/almalinux/Dockerfile) | extensionless text/data; first record: ARG CUDA_VERSION=12.6 |
| [`.ci/docker/almalinux/build.sh`](../../../../OSS/pytorch/.ci/docker/almalinux/build.sh) | .sh text/data; first record: set -exou pipefail |
| [`.ci/docker/build.sh`](../../../../OSS/pytorch/.ci/docker/build.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/ci_commit_pins/executorch.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/executorch.txt) | Documentation; opening: deb42f2a8e48f5032b4a98ee781a15fa87a157cf |
| [`.ci/docker/ci_commit_pins/halide.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/halide.txt) | Documentation; opening: 461c12871f336fe6f57b55d6a297f13ef209161b |
| [`.ci/docker/ci_commit_pins/huggingface-requirements.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/huggingface-requirements.txt) | Documentation; opening: transformers==5.14.1 soxr==0.5.0 |
| [`.ci/docker/ci_commit_pins/jax.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/jax.txt) | Documentation; opening: 0.9.0 |
| [`.ci/docker/ci_commit_pins/nccl-cu126.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/nccl-cu126.txt) | Documentation; opening: v2.29.3-1 |
| [`.ci/docker/ci_commit_pins/nccl.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/nccl.txt) | Documentation; opening: v2.32.3-1 |
| [`.ci/docker/ci_commit_pins/rocm-composable-kernel.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/rocm-composable-kernel.txt) | Documentation; opening: e2daf442864cfcbdedcaf891ebdaf5051ef481d0 |
| [`.ci/docker/ci_commit_pins/rocm-origami.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/rocm-origami.txt) | Documentation; opening: 0.0.3 |
| [`.ci/docker/ci_commit_pins/rocm-preview.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/rocm-preview.txt) | Documentation; opening: 10.3.0a20261110 |
| [`.ci/docker/ci_commit_pins/rust.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/rust.txt) | Documentation; opening: 1.97.1 |
| [`.ci/docker/ci_commit_pins/timm.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/timm.txt) | Documentation; opening: 43b549bfe9d680bc94284cfd0b611152d18e97d7 |
| [`.ci/docker/ci_commit_pins/torchbench.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/torchbench.txt) | Documentation; opening: c5ea24d7b94f95f6e8b2c402152583b5892eecab |
| [`.ci/docker/ci_commit_pins/triton-cpu.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/triton-cpu.txt) | Documentation; opening: 910ba2e98deb5180a5fb8f204f57cd6e71d2436a |
| [`.ci/docker/ci_commit_pins/triton-xpu.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/triton-xpu.txt) | Documentation; opening: 21b54fe7995cbea688d620c783e5eb069f0e991c |
| [`.ci/docker/ci_commit_pins/triton.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/triton.txt) | Documentation; opening: b7ddcf86c095de79527ba3098503e73158bb94bd |
| [`.ci/docker/ci_commit_pins/tvm-ffi.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/tvm-ffi.txt) | Documentation; opening: 0.1.12 |
| [`.ci/docker/ci_commit_pins/tvm.txt`](../../../../OSS/pytorch/.ci/docker/ci_commit_pins/tvm.txt) | Documentation; opening: 0.25.0.post1 |
| [`.ci/docker/common/cache_vision_models.sh`](../../../../OSS/pytorch/.ci/docker/common/cache_vision_models.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/common_utils.sh`](../../../../OSS/pytorch/.ci/docker/common/common_utils.sh) | .sh text/data; first record: if [ -n "$DEVTOOLSET_VERSION" ]; then |
| [`.ci/docker/common/install_acl.sh`](../../../../OSS/pytorch/.ci/docker/common/install_acl.sh) | .sh text/data; first record: set -eux |
| [`.ci/docker/common/install_amdsmi.sh`](../../../../OSS/pytorch/.ci/docker/common/install_amdsmi.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_base.sh`](../../../../OSS/pytorch/.ci/docker/common/install_base.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_cache.sh`](../../../../OSS/pytorch/.ci/docker/common/install_cache.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_clang.sh`](../../../../OSS/pytorch/.ci/docker/common/install_clang.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_conda.sh`](../../../../OSS/pytorch/.ci/docker/common/install_conda.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_conda_docker.sh`](../../../../OSS/pytorch/.ci/docker/common/install_conda_docker.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_cpython.sh`](../../../../OSS/pytorch/.ci/docker/common/install_cpython.sh) | .sh text/data; first record: set -uex -o pipefail |
| [`.ci/docker/common/install_cuda.sh`](../../../../OSS/pytorch/.ci/docker/common/install_cuda.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_cudss.sh`](../../../../OSS/pytorch/.ci/docker/common/install_cudss.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_cupti_python.sh`](../../../../OSS/pytorch/.ci/docker/common/install_cupti_python.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_cusparselt.sh`](../../../../OSS/pytorch/.ci/docker/common/install_cusparselt.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_docs_reqs.sh`](../../../../OSS/pytorch/.ci/docker/common/install_docs_reqs.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_executorch.sh`](../../../../OSS/pytorch/.ci/docker/common/install_executorch.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_gcc.sh`](../../../../OSS/pytorch/.ci/docker/common/install_gcc.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_halide.sh`](../../../../OSS/pytorch/.ci/docker/common/install_halide.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_inductor_benchmark_deps.sh`](../../../../OSS/pytorch/.ci/docker/common/install_inductor_benchmark_deps.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_jax.sh`](../../../../OSS/pytorch/.ci/docker/common/install_jax.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_jni.sh`](../../../../OSS/pytorch/.ci/docker/common/install_jni.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_lcov.sh`](../../../../OSS/pytorch/.ci/docker/common/install_lcov.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_libgomp.sh`](../../../../OSS/pytorch/.ci/docker/common/install_libgomp.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_libpng.sh`](../../../../OSS/pytorch/.ci/docker/common/install_libpng.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_linter.sh`](../../../../OSS/pytorch/.ci/docker/common/install_linter.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_llvm_tools.sh`](../../../../OSS/pytorch/.ci/docker/common/install_llvm_tools.sh) | .sh text/data; first record: set -eux |
| [`.ci/docker/common/install_magma.sh`](../../../../OSS/pytorch/.ci/docker/common/install_magma.sh) | .sh text/data; first record: set -eou pipefail |
| [`.ci/docker/common/install_magma_conda.sh`](../../../../OSS/pytorch/.ci/docker/common/install_magma_conda.sh) | .sh text/data; first record: set -eou pipefail |
| [`.ci/docker/common/install_mingw.sh`](../../../../OSS/pytorch/.ci/docker/common/install_mingw.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_mkl.sh`](../../../../OSS/pytorch/.ci/docker/common/install_mkl.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_mnist.sh`](../../../../OSS/pytorch/.ci/docker/common/install_mnist.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_nccl.sh`](../../../../OSS/pytorch/.ci/docker/common/install_nccl.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_nvpl.sh`](../../../../OSS/pytorch/.ci/docker/common/install_nvpl.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_onnx.sh`](../../../../OSS/pytorch/.ci/docker/common/install_onnx.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_openblas.sh`](../../../../OSS/pytorch/.ci/docker/common/install_openblas.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_openmpi.sh`](../../../../OSS/pytorch/.ci/docker/common/install_openmpi.sh) | .sh text/data; first record: sudo apt-get update |
| [`.ci/docker/common/install_patchelf.sh`](../../../../OSS/pytorch/.ci/docker/common/install_patchelf.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_python.sh`](../../../../OSS/pytorch/.ci/docker/common/install_python.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_pyzes.sh`](../../../../OSS/pytorch/.ci/docker/common/install_pyzes.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_rocm.sh`](../../../../OSS/pytorch/.ci/docker/common/install_rocm.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_rust.sh`](../../../../OSS/pytorch/.ci/docker/common/install_rust.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_torch_tpu.sh`](../../../../OSS/pytorch/.ci/docker/common/install_torch_tpu.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_triton.sh`](../../../../OSS/pytorch/.ci/docker/common/install_triton.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_user.sh`](../../../../OSS/pytorch/.ci/docker/common/install_user.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/common/install_xpu.sh`](../../../../OSS/pytorch/.ci/docker/common/install_xpu.sh) | .sh text/data; first record: set -xe |
| [`.ci/docker/common/patch_libstdc.sh`](../../../../OSS/pytorch/.ci/docker/common/patch_libstdc.sh) | .sh text/data; first record: set -xe |
| [`.ci/docker/common/patches/sccache-nvcc-13.3-dryrun-parsing.patch`](../../../../OSS/pytorch/.ci/docker/common/patches/sccache-nvcc-13.3-dryrun-parsing.patch) | .patch text/data; first record: diff --git a/src/compiler/cicc.rs b/src/compiler/cicc.rs |
| [`.ci/docker/common/requirements_tpu.txt`](../../../../OSS/pytorch/.ci/docker/common/requirements_tpu.txt) | Documentation: Base dependencies (optional, un-comment if you want to include base reqs automatically); -r requirements.txt; JAX & TPU v7 artifact registries; Pinned Versions |
| [`.ci/docker/java/jni.h`](../../../../OSS/pytorch/.ci/docker/java/jni.h) | C/C++ source/header; notable declarations: _jobject, _jclass, _jstring, _jarray, _jobjectArray, _jbooleanArray, _jbyteArray, _jcharArray |
| [`.ci/docker/linter-cuda/Dockerfile`](../../../../OSS/pytorch/.ci/docker/linter-cuda/Dockerfile) | extensionless text/data; first record: ARG UBUNTU_VERSION |
| [`.ci/docker/linter/Dockerfile`](../../../../OSS/pytorch/.ci/docker/linter/Dockerfile) | extensionless text/data; first record: ARG UBUNTU_VERSION |
| [`.ci/docker/manywheel/Dockerfile_2_28`](../../../../OSS/pytorch/.ci/docker/manywheel/Dockerfile_2_28) | extensionless text/data; first record: ARG BASE_CUDA_VERSION=12.6 |
| [`.ci/docker/manywheel/Dockerfile_2_28_aarch64`](../../../../OSS/pytorch/.ci/docker/manywheel/Dockerfile_2_28_aarch64) | extensionless text/data; first record: ARG BASE_CUDA_VERSION=13.2 |
| [`.ci/docker/manywheel/Dockerfile_s390x`](../../../../OSS/pytorch/.ci/docker/manywheel/Dockerfile_s390x) | extensionless text/data; first record: FROM quay.io/pypa/manylinux_2_28_s390x as base |
| [`.ci/docker/manywheel/build.sh`](../../../../OSS/pytorch/.ci/docker/manywheel/build.sh) | .sh text/data; first record: set -exou pipefail |
| [`.ci/docker/manywheel/s390_scripts/build.sh`](../../../../OSS/pytorch/.ci/docker/manywheel/s390_scripts/build.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/manywheel/s390_scripts/build_utils.sh`](../../../../OSS/pytorch/.ci/docker/manywheel/s390_scripts/build_utils.sh) | .sh text/data; first record: OPENSSL_DOWNLOAD_URL=https://github.com/openssl/openssl/releases/download/OpenSSL_1_1_1l/ # @lint-ignore |
| [`.ci/docker/manywheel/s390_scripts/dependencies_s390x.sh`](../../../../OSS/pytorch/.ci/docker/manywheel/s390_scripts/dependencies_s390x.sh) | .sh text/data; first record: set -ex |
| [`.ci/docker/requirements-ci.txt`](../../../../OSS/pytorch/.ci/docker/requirements-ci.txt) | Documentation: Python dependencies required for unit tests; the expected output based on previous runs; Pin hypothesis to avoid flakiness: (PyTorch repository reference in source file) Only mkl-static and mk… |
| [`.ci/docker/requirements-docs.txt`](../../../../OSS/pytorch/.ci/docker/requirements-docs.txt) | Documentation: spawning a subprocess per math expression, ~20% faster writes); The following are required to build torch.distributed.elastic.rendezvous.etcd* docs; opening: sphinx==7.2.6 #Description: This is u… |
| [`.ci/docker/triton_version.txt`](../../../../OSS/pytorch/.ci/docker/triton_version.txt) | Documentation; opening: 3.9.0 |
| [`.ci/docker/triton_xpu_version.txt`](../../../../OSS/pytorch/.ci/docker/triton_xpu_version.txt) | Documentation; opening: 3.9.1 |
| [`.ci/docker/ubuntu-cross-riscv/Dockerfile`](../../../../OSS/pytorch/.ci/docker/ubuntu-cross-riscv/Dockerfile) | extensionless text/data; first record: ARG UBUNTU_VERSION |
| [`.ci/docker/ubuntu-rocm/.gitignore`](../../../../OSS/pytorch/.ci/docker/ubuntu-rocm/.gitignore) | Empty or comment-only extensionless file; retained for build, tooling, or test structure. |
| [`.ci/docker/ubuntu-rocm/Dockerfile`](../../../../OSS/pytorch/.ci/docker/ubuntu-rocm/Dockerfile) | extensionless text/data; first record: ARG UBUNTU_VERSION |
| [`.ci/docker/ubuntu-xpu/Dockerfile`](../../../../OSS/pytorch/.ci/docker/ubuntu-xpu/Dockerfile) | extensionless text/data; first record: ARG UBUNTU_VERSION |
| [`.ci/docker/ubuntu/Dockerfile`](../../../../OSS/pytorch/.ci/docker/ubuntu/Dockerfile) | extensionless text/data; first record: ARG UBUNTU_VERSION=22.04 |
| [`.ci/flash-attention/build.sh`](../../../../OSS/pytorch/.ci/flash-attention/build.sh) | .sh text/data; first record: set -ex -o pipefail |
| [`.ci/libtorch/extract_libtorch_from_wheel.py`](../../../../OSS/pytorch/.ci/libtorch/extract_libtorch_from_wheel.py) | Python module; top-level: find_wheel, parse_version_from_wheel, extract_wheel, should_exclude_lib, _is_lib_file, copy_libraries, fix_rpath; Extract libtorch package from a PyTorch wheel. |
| [`.ci/libtorch/smoke_test_extract_libtorch.py`](../../../../OSS/pytorch/.ci/libtorch/smoke_test_extract_libtorch.py) | Python module; top-level: main; Smoke test for extracted libtorch: fully load libtorch.so via its $ORIGIN RPATH. |
| [`.ci/magma/.gitignore`](../../../../OSS/pytorch/.ci/magma/.gitignore) | extensionless text/data; first record: output/ |
| [`.ci/magma/Makefile`](../../../../OSS/pytorch/.ci/magma/Makefile) | Build/configuration source; controls build or generated targets |
| [`.ci/magma/README.md`](../../../../OSS/pytorch/.ci/magma/README.md) | Documentation: Magma; Building; Using `docker`; Using `podman`; opening: This folder contains the scripts and configurations to build magma, statically linked for various versions of CUDA. |
| [`.ci/magma/build_magma.sh`](../../../../OSS/pytorch/.ci/magma/build_magma.sh) | .sh text/data; first record: set -eou pipefail |
| [`.ci/magma/package_files/CMake.patch`](../../../../OSS/pytorch/.ci/magma/package_files/CMake.patch) | .patch text/data; first record: --- CMake.src.cuda 2023-03-29 10:05:32.136954140 +0000 |
| [`.ci/magma/package_files/build.sh`](../../../../OSS/pytorch/.ci/magma/package_files/build.sh) | .sh text/data; first record: CUDA__VERSION=$(nvcc --version\|sed -n 4p\|cut -f5 -d" "\|cut -f1 -d",") |
| [`.ci/magma/package_files/cmakelists.patch`](../../../../OSS/pytorch/.ci/magma/package_files/cmakelists.patch) | .patch text/data; first record: diff --git a/CMakeLists.txt b/CMakeLists.txt |
| [`.ci/magma/package_files/cuda13.patch`](../../../../OSS/pytorch/.ci/magma/package_files/cuda13.patch) | .patch text/data; first record: diff --git a/interface_cuda/interface.cpp b/interface_cuda/interface.cpp |
| [`.ci/magma/package_files/getrf_nbparam.patch`](../../../../OSS/pytorch/.ci/magma/package_files/getrf_nbparam.patch) | .patch text/data; first record: diff --git a/control/get_batched_crossover.cpp b/control/get_batched_crossover.cpp |
| [`.ci/magma/package_files/getrf_shfl.patch`](../../../../OSS/pytorch/.ci/magma/package_files/getrf_shfl.patch) | .patch text/data; first record: diff --git a/src/zgetrf_batched.cpp b/src/zgetrf_batched.cpp |
| [`.ci/magma/package_files/magma-2.6.1.sha256`](../../../../OSS/pytorch/.ci/magma/package_files/magma-2.6.1.sha256) | .sha256 text/data; first record: 6cd83808c6e8bc7a44028e05112b3ab4e579bcc73202ed14733f66661127e213 magma-2.6.1.tar.gz |
| [`.ci/magma/package_files/thread_queue.patch`](../../../../OSS/pytorch/.ci/magma/package_files/thread_queue.patch) | .patch text/data; first record: --- control/thread_queue.cpp 2016-08-30 06:37:49.000000000 -0700 |
| [`.ci/pytorch/.shellcheckrc`](../../../../OSS/pytorch/.ci/pytorch/.shellcheckrc) | extensionless text/data; first record: source-path=SCRIPTDIR |
| [`.ci/pytorch/README.md`](../../../../OSS/pytorch/.ci/pytorch/README.md) | Documentation; opening: This directory contains scripts for our continuous integration. |
| [`.ci/pytorch/binary_linux_test.sh`](../../../../OSS/pytorch/.ci/pytorch/binary_linux_test.sh) | .sh text/data; first record: OUTPUT_SCRIPT=${OUTPUT_SCRIPT:-/home/circleci/project/ci_test_script.sh} |
| [`.ci/pytorch/binary_populate_env.sh`](../../../../OSS/pytorch/.ci/pytorch/binary_populate_env.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/pytorch/binary_upload.sh`](../../../../OSS/pytorch/.ci/pytorch/binary_upload.sh) | .sh text/data; first record: set -euo pipefail |
| [`.ci/pytorch/binary_windows_build.sh`](../../../../OSS/pytorch/.ci/pytorch/binary_windows_build.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/pytorch/binary_windows_test.sh`](../../../../OSS/pytorch/.ci/pytorch/binary_windows_test.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/pytorch/build.sh`](../../../../OSS/pytorch/.ci/pytorch/build.sh) | .sh text/data; first record: set -ex -o pipefail |
| [`.ci/pytorch/check_binary.sh`](../../../../OSS/pytorch/.ci/pytorch/check_binary.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/pytorch/check_wheel_soabi.py`](../../../../OSS/pytorch/.ci/pytorch/check_wheel_soabi.py) | Python module; top-level: EXTENSION_SUFFIXES, MEMBER_RE, CheckFailed, filename_tags, metadata_tags, extension_members, abi_from_member; Check that a built wheel is self-consistent about its extension module ABI… |
| [`.ci/pytorch/codegen-test.sh`](../../../../OSS/pytorch/.ci/pytorch/codegen-test.sh) | .sh text/data; first record: set -eu -o pipefail |
| [`.ci/pytorch/common-build.sh`](../../../../OSS/pytorch/.ci/pytorch/common-build.sh) | .sh text/data; first record: if [[ "$BUILD_ENVIRONMENT" != *win-* ]]; then |
| [`.ci/pytorch/common.sh`](../../../../OSS/pytorch/.ci/pytorch/common.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/common_utils.sh" |
| [`.ci/pytorch/common_utils.sh`](../../../../OSS/pytorch/.ci/pytorch/common_utils.sh) | .sh text/data; first record: log() { printf '%s\n' "$*"; } |
| [`.ci/pytorch/cpp_doc_push_script.sh`](../../../../OSS/pytorch/.ci/pytorch/cpp_doc_push_script.sh) | .sh text/data; first record: pt_checkout="${GITHUB_WORKSPACE:-/var/lib/jenkins/workspace}" |
| [`.ci/pytorch/docker-build-test.sh`](../../../../OSS/pytorch/.ci/pytorch/docker-build-test.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/common.sh" |
| [`.ci/pytorch/docs-test.sh`](../../../../OSS/pytorch/.ci/pytorch/docs-test.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/common.sh" |
| [`.ci/pytorch/fake_numpy/numpy.py`](../../../../OSS/pytorch/.ci/pytorch/fake_numpy/numpy.py) | Python module |
| [`.ci/pytorch/generate_ck_config_h.cmake`](../../../../OSS/pytorch/.ci/pytorch/generate_ck_config_h.cmake) | Build/configuration source; key forms: config_in, SUPPORTED_GPU_TARGETS, ck_option, CK_ENABLE_ALL_DTYPES, CK_ENABLE_, CK_ENABLE_DPP_KERNELS, CK_USE_FP8_ON_UNSUPPORTED_ARCH, unknown |
| [`.ci/pytorch/macos-build-test.sh`](../../../../OSS/pytorch/.ci/pytorch/macos-build-test.sh) | .sh text/data; first record: if [ -z "${BUILD_ENVIRONMENT}" ] \|\| [[ "${BUILD_ENVIRONMENT}" == *-build* ]]; then |
| [`.ci/pytorch/macos-build.sh`](../../../../OSS/pytorch/.ci/pytorch/macos-build.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/macos-common.sh" |
| [`.ci/pytorch/macos-common.sh`](../../../../OSS/pytorch/.ci/pytorch/macos-common.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/common.sh" |
| [`.ci/pytorch/macos-test.sh`](../../../../OSS/pytorch/.ci/pytorch/macos-test.sh) | .sh text/data; first record: set -x |
| [`.ci/pytorch/multigpu-test.sh`](../../../../OSS/pytorch/.ci/pytorch/multigpu-test.sh) | .sh text/data; first record: source "$(dirname "${BASH_SOURCE[0]}")/common.sh" |
| [`.ci/pytorch/numba-cuda-13.patch`](../../../../OSS/pytorch/.ci/pytorch/numba-cuda-13.patch) | .patch text/data; first record: From 6e08c9d08e9de59c7af28b720289debbbd384764 Mon Sep 17 00:00:00 2001 |
| [`.ci/pytorch/print_sccache_log.py`](../../../../OSS/pytorch/.ci/pytorch/print_sccache_log.py) | Python module; top-level: log_file_path |
| [`.ci/pytorch/python_doc_push_script.sh`](../../../../OSS/pytorch/.ci/pytorch/python_doc_push_script.sh) | .sh text/data; first record: pt_checkout="${GITHUB_WORKSPACE:-/var/lib/jenkins/workspace}" |
| [`.ci/pytorch/rocm_preflight.py`](../../../../OSS/pytorch/.ci/pytorch/rocm_preflight.py) | Python module; top-level: _PG_TIMEOUT, _worker, main; Fast ROCm/RCCL pre-flight health check for distributed CI shards. |
| [`.ci/pytorch/rocm_utils.sh`](../../../../OSS/pytorch/.ci/pytorch/rocm_utils.sh) | .sh text/data; first record: ROCM_UTILS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" |
| [`.ci/pytorch/run_tests.sh`](../../../../OSS/pytorch/.ci/pytorch/run_tests.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/pytorch/smoke_test/check_binary_symbols.py`](../../../../OSS/pytorch/.ci/pytorch/smoke_test/check_binary_symbols.py) | Python module; top-level: PRE_CXX11_SYMBOLS, CXX11_SYMBOLS, LIBTORCH_NAMESPACE_LIST, STATICALLY_LINKED_CXX11_ABI, _apply_libtorch_symbols, LIBTORCH_CXX11_PATTERNS, LIBTORCH_PRE_CXX11_PATTERNS |
| [`.ci/pytorch/smoke_test/check_gomp.py`](../../../../OSS/pytorch/.ci/pytorch/smoke_test/check_gomp.py) | Python module; top-level: get_gomp_thread, main |
| [`.ci/pytorch/smoke_test/check_wheel_tags.py`](../../../../OSS/pytorch/.ci/pytorch/smoke_test/check_wheel_tags.py) | Python module; top-level: EXPECTED_PLATFORM_TAGS, _extract_wheel_tags, _extract_installed_wheel_tags, check_wheel_platform_tag, _check_dylibs_minos, check_mac_wheel_minos; Validate wheel platform tags and macOS… |
| [`.ci/pytorch/smoke_test/max_autotune.py`](../../../../OSS/pytorch/.ci/pytorch/smoke_test/max_autotune.py) | Python module; top-level: Net, train, test, timed, main |
| [`.ci/pytorch/smoke_test/smoke_test.py`](../../../../OSS/pytorch/.ci/pytorch/smoke_test/smoke_test.py) | Python module; top-level: gpu_arch_type, channel, package_type, target_os, BASE_DIR, PYTORCH_ROOT, is_cuda_system |
| [`.ci/pytorch/test.sh`](../../../../OSS/pytorch/.ci/pytorch/test.sh) | .sh text/data; first record: set -ex -o pipefail |
| [`.ci/pytorch/test_example_code/CMakeLists.txt`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/CMakeLists.txt) | Documentation; opening: cmake_minimum_required(VERSION 3.10 FATAL_ERROR) project(simple-torch-test) |
| [`.ci/pytorch/test_example_code/check-torch-cuda.cpp`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/check-torch-cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`.ci/pytorch/test_example_code/check-torch-mkl.cpp`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/check-torch-mkl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`.ci/pytorch/test_example_code/check-torch-xnnpack.cpp`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/check-torch-xnnpack.cpp) | C/C++ source/header; follow included declarations and callers |
| [`.ci/pytorch/test_example_code/cnn_smoke.py`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/cnn_smoke.py) | Python module; top-level: SimpleCNN, device, net, net_inputs, outputs, criterion, optimizer; It's used to check basic rnn features with cuda. |
| [`.ci/pytorch/test_example_code/cnn_smoke_win_arm64.py`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/cnn_smoke_win_arm64.py) | Python module; top-level: SimpleCNN; It's used to check basic rnn features with cpu-only. |
| [`.ci/pytorch/test_example_code/rnn_smoke.py`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/rnn_smoke.py) | Python module; top-level: device, rnn, inputs, h0; It's used to check basic rnn features with cuda. |
| [`.ci/pytorch/test_example_code/rnn_smoke_win_arm64.py`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/rnn_smoke_win_arm64.py) | Python module; top-level: rnn, inputs, h0; It's used to check basic rnn features with cpu-only. |
| [`.ci/pytorch/test_example_code/simple-torch-test.cpp`](../../../../OSS/pytorch/.ci/pytorch/test_example_code/simple-torch-test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`.ci/pytorch/test_fa3_abi_stable.sh`](../../../../OSS/pytorch/.ci/pytorch/test_fa3_abi_stable.sh) | .sh text/data; first record: set -ex -o pipefail |
| [`.ci/pytorch/torch_trace.sh`](../../../../OSS/pytorch/.ci/pytorch/torch_trace.sh) | .sh text/data; first record: setup_torch_trace() { |
| [`.ci/pytorch/win-arm64-build.ps1`](../../../../OSS/pytorch/.ci/pytorch/win-arm64-build.ps1) | .ps1 text/data; first record: if (-not (Test-Path "pyproject.toml")) { |
| [`.ci/pytorch/win-arm64-test.sh`](../../../../OSS/pytorch/.ci/pytorch/win-arm64-test.sh) | .sh text/data; first record: set -ex -o pipefail |
| [`.ci/pytorch/win-build.sh`](../../../../OSS/pytorch/.ci/pytorch/win-build.sh) | .sh text/data; first record: if [ ! -f pyproject.toml ]; then |
| [`.ci/pytorch/win-test-helpers/arm64/build_pytorch.ps1`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/arm64/build_pytorch.ps1) | .ps1 text/data; first record: if ($env:DEBUG -eq "1") { |
| [`.ci/pytorch/win-test-helpers/build_pytorch.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/build_pytorch.bat) | .bat text/data; first record: if "%DEBUG%" == "1" ( |
| [`.ci/pytorch/win-test-helpers/choose_runtime_cuda_version.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/choose_runtime_cuda_version.bat) | .bat text/data; first record: REM The first argument should the CUDA version |
| [`.ci/pytorch/win-test-helpers/installation-helpers/activate_miniconda3.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/installation-helpers/activate_miniconda3.bat) | .bat text/data; first record: if "%BUILD_ENVIRONMENT%"=="" ( |
| [`.ci/pytorch/win-test-helpers/installation-helpers/install_magma.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/installation-helpers/install_magma.bat) | .bat text/data; first record: if "%CUDA_VERSION%" == "cpu" ( |
| [`.ci/pytorch/win-test-helpers/installation-helpers/install_sccache.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/installation-helpers/install_sccache.bat) | .bat text/data; first record: mkdir %TMP_DIR_WIN%\bin |
| [`.ci/pytorch/win-test-helpers/run_python_nn_smoketests.py`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/run_python_nn_smoketests.py) | Python module; top-level: COMMON_TESTS, GPU_TESTS |
| [`.ci/pytorch/win-test-helpers/setup_pytorch_env.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/setup_pytorch_env.bat) | .bat text/data; first record: set PATH=C:\Program Files\CMake\bin;C:\Program Files\7-Zip;C:\ProgramData\chocolatey\bin;C:\Program Files\Git\cmd;C:\Program Files\Amazon\AWSCLI;C:\Program Files\Amazon\AWSCLI\bin;… |
| [`.ci/pytorch/win-test-helpers/test_custom_backend.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/test_custom_backend.bat) | .bat text/data; first record: call %SCRIPT_HELPERS_DIR%\setup_pytorch_env.bat |
| [`.ci/pytorch/win-test-helpers/test_custom_script_ops.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/test_custom_script_ops.bat) | .bat text/data; first record: call %SCRIPT_HELPERS_DIR%\setup_pytorch_env.bat |
| [`.ci/pytorch/win-test-helpers/test_distributed.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/test_distributed.bat) | .bat text/data; first record: REM The first argument should lead to the python interpreter |
| [`.ci/pytorch/win-test-helpers/test_libtorch.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/test_libtorch.bat) | .bat text/data; first record: call %SCRIPT_HELPERS_DIR%\setup_pytorch_env.bat |
| [`.ci/pytorch/win-test-helpers/test_openreg.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/test_openreg.bat) | .bat text/data; first record: call %SCRIPT_HELPERS_DIR%\setup_pytorch_env.bat |
| [`.ci/pytorch/win-test-helpers/test_python_shard.bat`](../../../../OSS/pytorch/.ci/pytorch/win-test-helpers/test_python_shard.bat) | .bat text/data; first record: call %SCRIPT_HELPERS_DIR%\setup_pytorch_env.bat |
| [`.ci/pytorch/win-test.sh`](../../../../OSS/pytorch/.ci/pytorch/win-test.sh) | .sh text/data; first record: set -ex -o pipefail |
| [`.ci/pytorch/windows/arm64/bootstrap_apl.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_apl.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_buildtools.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_buildtools.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_git.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_git.bat) | .bat text/data; first record: :: we need to install newer version of Git manually as "-submodules" function is not supported in the default version of runner. |
| [`.ci/pytorch/windows/arm64/bootstrap_libuv.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_libuv.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_openblas.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_openblas.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_python.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_python.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_rust.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_rust.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_sccache.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_sccache.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/arm64/bootstrap_tests.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/bootstrap_tests.bat) | .bat text/data; first record: :: change to source directory |
| [`.ci/pytorch/windows/arm64/build_libtorch.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/build_libtorch.bat) | .bat text/data; first record: @echo on |
| [`.ci/pytorch/windows/arm64/build_pytorch.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/build_pytorch.bat) | .bat text/data; first record: @echo on |
| [`.ci/pytorch/windows/arm64/smoke_test.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/arm64/smoke_test.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/internal/7z_install.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/7z_install.bat) | .bat text/data; first record: @echo off |
| [`.ci/pytorch/windows/internal/cuda_install.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/cuda_install.bat) | .bat text/data; first record: @echo on |
| [`.ci/pytorch/windows/internal/driver_update.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/driver_update.bat) | .bat text/data; first record: set WIN_DRIVER_VN=580.88 |
| [`.ci/pytorch/windows/internal/install_python.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/install_python.bat) | .bat text/data; first record: set ADDITIONAL_OPTIONS="" |
| [`.ci/pytorch/windows/internal/smoke_test.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/smoke_test.bat) | .bat text/data; first record: set SRC_DIR=%~dp0 |
| [`.ci/pytorch/windows/internal/static_lib_test.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/static_lib_test.bat) | .bat text/data; first record: set SRC_DIR=%~dp0 |
| [`.ci/pytorch/windows/internal/vc_install_helper.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/vc_install_helper.bat) | .bat text/data; first record: if "%VC_YEAR%" == "2022" powershell windows/internal/vs2022_install.ps1 |
| [`.ci/pytorch/windows/internal/vs2022_install.ps1`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/vs2022_install.ps1) | .ps1 text/data; first record: $VS_DOWNLOAD_LINK = "https://download.visualstudio.microsoft.com/download/pr/8f480125-28b8-4a2c-847c-c2b02a8cdd1b/64be21d4ada005d7d07896ed0b004c322409bd04d6e8eba4c03c9fa39c928e7a/v… |
| [`.ci/pytorch/windows/internal/xpu_install.bat`](../../../../OSS/pytorch/.ci/pytorch/windows/internal/xpu_install.bat) | .bat text/data; first record: @echo on |
| [`.ci/wheel/README.md`](../../../../OSS/pytorch/.ci/wheel/README.md) | Documentation: CD wheel build pipelines; Stage sequence; Per-platform orchestration; Shared code -- `_common.py`; opening: Python-driven pipelines that build the nightly / release PyTorch **wheels** for the thr… |
| [`.ci/wheel/_common.py`](../../../../OSS/pytorch/.ci/wheel/_common.py) | Python module; top-level: _BASH_IDENT_RE, NUMPY_PINS, get_env_flag_or_set_default, shell_quote, _to_posix_path_list, write_env_exports, download; Helpers shared across the Linux, Windows, and macOS CD wheel pip… |
| [`.ci/wheel/linux/LICENSE`](../../../../OSS/pytorch/.ci/wheel/linux/LICENSE) | extensionless text/data; first record: The MIT License (MIT) |
| [`.ci/wheel/linux/build.sh`](../../../../OSS/pytorch/.ci/wheel/linux/build.sh) | .sh text/data; first record: set -ex |
| [`.ci/wheel/linux/build_all.sh`](../../../../OSS/pytorch/.ci/wheel/linux/build_all.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/wheel/linux/build_common.sh`](../../../../OSS/pytorch/.ci/wheel/linux/build_common.sh) | .sh text/data; first record: set -ex |
| [`.ci/wheel/linux/build_cpu.sh`](../../../../OSS/pytorch/.ci/wheel/linux/build_cpu.sh) | .sh text/data; first record: set -ex |
| [`.ci/wheel/linux/build_env_setup.py`](../../../../OSS/pytorch/.ci/wheel/linux/build_env_setup.py) | Python module; top-level: CUDA_BUILD_ENV_STATIC, CUDA_BUILD_ENV_DEFAULTS, TORCH_CUDA_ARCH_LIST_TABLE, _PTX_ARCHES, _is_release_build, _ptx_arches, torch_cuda_arch_list; GPU/toolchain environment setup (runs onc… |
| [`.ci/wheel/linux/build_install_deps.py`](../../../../OSS/pytorch/.ci/wheel/linux/build_install_deps.py) | Python module; top-level: is_rocm_py315, prefer_target_python_pkgconfig, main; Install build-time dependencies for a PyTorch wheel build. |
| [`.ci/wheel/linux/build_libtorch.sh`](../../../../OSS/pytorch/.ci/wheel/linux/build_libtorch.sh) | .sh text/data; first record: set -e pipefail |
| [`.ci/wheel/linux/build_wheel.py`](../../../../OSS/pytorch/.ci/wheel/linux/build_wheel.py) | Python module; top-level: configure_blas_env, main; Build a PyTorch wheel inside a manylinux container. |
| [`.ci/wheel/linux/repair_wheel.py`](../../../../OSS/pytorch/.ci/wheel/linux/repair_wheel.py) | Python module; top-level: PATCHELF, DependencyCopier, wheel_platform_tags, BundledLib, detect_libgomp, copy_runtime_dependencies, cuda_rpaths; Repair a PyTorch wheel: bundle runtime deps, set RPATHs, retag plat… |
| [`.ci/wheel/linux/set_desired_python.sh`](../../../../OSS/pytorch/.ci/wheel/linux/set_desired_python.sh) | .sh text/data; first record: if [[ -z "$DESIRED_PYTHON" ]]; then |
| [`.ci/wheel/mac/build.sh`](../../../../OSS/pytorch/.ci/wheel/mac/build.sh) | .sh text/data; first record: set -ex |
| [`.ci/wheel/mac/build_all_macos_wheels.sh`](../../../../OSS/pytorch/.ci/wheel/mac/build_all_macos_wheels.sh) | .sh text/data; first record: set -eux -o pipefail |
| [`.ci/wheel/mac/build_env_setup.py`](../../../../OSS/pytorch/.ci/wheel/mac/build_env_setup.py) | Python module; top-level: MACOS_BUILD_ENV, OMP_PREFIX, main; macOS arm64 build environment setup (runs once per Python before the build). |
| [`.ci/wheel/mac/build_install_deps.py`](../../../../OSS/pytorch/.ci/wheel/mac/build_install_deps.py) | Python module; top-level: OMP_PREFIX, preinstall_cp315_build_deps, main; Install build-time dependencies for the macOS arm64 wheel build. |
| [`.ci/wheel/mac/build_wheel.py`](../../../../OSS/pytorch/.ci/wheel/mac/build_wheel.py) | Python module; top-level: MACOS_PLATFORM, main; Build a macOS arm64 PyTorch wheel. |
| [`.ci/wheel/mac/install_libomp.sh`](../../../../OSS/pytorch/.ci/wheel/mac/install_libomp.sh) | .sh text/data; first record: retry () { |
| [`.ci/wheel/mac/repair_wheel.py`](../../../../OSS/pytorch/.ci/wheel/mac/repair_wheel.py) | Python module; top-level: DELOCATE_PIN, ensure_delocate, main; Repair (delocate) macOS arm64 wheels so they are self-contained. |
| [`.ci/wheel/windows/build_env_setup.py`](../../../../OSS/pytorch/.ci/wheel/windows/build_env_setup.py) | Python module; top-level: WIN_CI_DIR, COMMON_BUILD_ENV, CPU_BUILD_ENV, CUDA_BUILD_ENV_STATIC, TORCH_CUDA_ARCH_LIST_TABLE, MAGMA_VERSION, MAGMA_URL_TEMPLATE; GPU/toolchain environment setup for Windows manywheel… |
| [`.ci/wheel/windows/build_install_deps.py`](../../../../OSS/pytorch/.ci/wheel/windows/build_install_deps.py) | Python module; top-level: _HERE, WIN_CI_DIR, PYTORCH_ROOT, PIP_PACKAGES, XPU_PIP_PACKAGES, LIBUV_URL, install_libuv; Install build-time dependencies for a PyTorch Windows wheel build. |
| [`.ci/wheel/windows/build_wheel.py`](../../../../OSS/pytorch/.ci/wheel/windows/build_wheel.py) | Python module; top-level: main; Build a PyTorch wheel on Windows. |
| [`.ci/wheel/windows/set_desired_python.sh`](../../../../OSS/pytorch/.ci/wheel/windows/set_desired_python.sh) | .sh text/data; first record: set -e |
| [`.claude/hooks/claude_code/time-budget.sh`](../../../../OSS/pytorch/.claude/hooks/claude_code/time-budget.sh) | .sh text/data; first record: trap 'exit 0' EXIT |
| [`.claude/skills`](../../../../OSS/pytorch/.claude/skills) | Tracked path; file unavailable in this checkout. |
| [`.ctags.d/pytorch.ctags`](../../../../OSS/pytorch/.ctags.d/pytorch.ctags) | .ctags text/data; first record: --exclude=build/* |
| [`.devcontainer/Dockerfile`](../../../../OSS/pytorch/.devcontainer/Dockerfile) | extensionless text/data; first record: FROM mcr.microsoft.com/vscode/devcontainers/base:ubuntu-22.04 |
| [`.devcontainer/README.md`](../../../../OSS/pytorch/.devcontainer/README.md) | Documentation: Step by step guide on using PyTorch's DevContainer; Step 1: Install VSCode; Step 2: Install DevContainer Extension; Step 3: Install Docker and Add Current Login User to Docker Group; opening: Usi… |
| [`.devcontainer/cpu/devcontainer.json`](../../../../OSS/pytorch/.devcontainer/cpu/devcontainer.json) | JSON data/config; inspect entries as data/config |
| [`.devcontainer/cuda/devcontainer.json`](../../../../OSS/pytorch/.devcontainer/cuda/devcontainer.json) | JSON data/config; inspect entries as data/config |
| [`.devcontainer/cuda/requirements.txt`](../../../../OSS/pytorch/.devcontainer/cuda/requirements.txt) | Documentation; opening: cmake ninja |
| [`.devcontainer/scripts/install-dev-tools.sh`](../../../../OSS/pytorch/.devcontainer/scripts/install-dev-tools.sh) | .sh text/data; first record: pip install -r requirements.txt |
| [`.devcontainer/scripts/update_alternatives_clang.sh`](../../../../OSS/pytorch/.devcontainer/scripts/update_alternatives_clang.sh) | .sh text/data; first record: update_alternatives() { |
| [`.spin/cmds.py`](../../../../OSS/pytorch/.spin/cmds.py) | Python module; top-level: CWD, file_digest, _hash_file, _hash_files, _read_hashes, _updated_hashes, regenerate_version |
| [`.vscode/extensions.json`](../../../../OSS/pytorch/.vscode/extensions.json) | JSON data/config; inspect entries as data/config |
| [`.vscode/settings_recommended.json`](../../../../OSS/pytorch/.vscode/settings_recommended.json) | JSON data/config; inspect entries as data/config |

</details>
