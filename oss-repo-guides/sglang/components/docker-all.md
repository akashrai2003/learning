# docker: all

**Scope:** docker · **Tracked files:** 32 · **Revision:** 0d311f2508d8

Container build and deployment variants encode dependency/platform compatibility; compare build stages and runtime command.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 32 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docker/Dockerfile :L1-L25](../../../../OSS/sglang/docker/Dockerfile#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/Dockerfile.cu134 :L1-L25](../../../../OSS/sglang/docker/Dockerfile.cu134#L1-L25) | .cu134 | .cu134 file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/arm64.Dockerfile :L1-L25](../../../../OSS/sglang/docker/arm64.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/beam/beam.Dockerfile :L1-L25](../../../../OSS/sglang/docker/beam/beam.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/ci.Dockerfile :L1-L25](../../../../OSS/sglang/docker/ci.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/compose.yaml :L1-L25](../../../../OSS/sglang/docker/compose.yaml#L1-L25) | .yaml | Config sections/keys: services |
| [docker/configs/.zshrc :L1-L25](../../../../OSS/sglang/docker/configs/.zshrc#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/configs/opt/.gitconfig :L1-L25](../../../../OSS/sglang/docker/configs/opt/.gitconfig#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/configs/opt/.tmux.conf :L1-L25](../../../../OSS/sglang/docker/configs/opt/.tmux.conf#L1-L25) | .conf | .conf file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/configs/opt/.vimrc :L1-L25](../../../../OSS/sglang/docker/configs/opt/.vimrc#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/configs/yank :L1-L12](../../../../OSS/sglang/docker/configs/yank#L1-L12) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/k8s-sglang-distributed-sts.yaml :L1-L25](../../../../OSS/sglang/docker/k8s-sglang-distributed-sts.yaml#L1-L25) | .yaml | Config sections/keys: apiVersion, kind, metadata, spec, apiVersion, kind, metadata, spec, apiVersion, kind |
| [docker/k8s-sglang-service.yaml :L1-L25](../../../../OSS/sglang/docker/k8s-sglang-service.yaml#L1-L25) | .yaml | Config sections/keys: apiVersion, kind, metadata, spec, apiVersion, kind, metadata, handler, apiVersion, kind |
| [docker/mega-release-ref.txt :L1-L1](../../../../OSS/sglang/docker/mega-release-ref.txt#L1-L1) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/mega-release.md :L1-L25](../../../../OSS/sglang/docker/mega-release.md#L1-L25) | .md | Headings: NVIDIA megakernel versions in Docker images; Preparing a release |
| [docker/musa.Dockerfile :L1-L25](../../../../OSS/sglang/docker/musa.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/muse_gfx1250/launch.sh :L1-L25](../../../../OSS/sglang/docker/muse_gfx1250/launch.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/muse_gfx1250/muse_gfx1250_tp8_ep8_tuned_grouped_fmoe.csv :L1-L18](../../../../OSS/sglang/docker/muse_gfx1250/muse_gfx1250_tp8_ep8_tuned_grouped_fmoe.csv#L1-L18) | .csv | .csv file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/npu.Dockerfile :L1-L25](../../../../OSS/sglang/docker/npu.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/patches/sgl-kernel-gfx1151.sh :L1-L25](../../../../OSS/sglang/docker/patches/sgl-kernel-gfx1151.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/rocm-gfx1151.Dockerfile :L1-L25](../../../../OSS/sglang/docker/rocm-gfx1151.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/rocm.Dockerfile :L1-L25](../../../../OSS/sglang/docker/rocm.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sagemaker.Dockerfile :L1-L6](../../../../OSS/sglang/docker/sagemaker.Dockerfile#L1-L6) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/serve :L1-L25](../../../../OSS/sglang/docker/serve#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sgl-deep-ep-v25.Dockerfile :L1-L25](../../../../OSS/sglang/docker/sgl-deep-ep-v25.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sgl-deep-ep.Dockerfile :L1-L25](../../../../OSS/sglang/docker/sgl-deep-ep.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sgl-deep-gemm.Dockerfile :L1-L25](../../../../OSS/sglang/docker/sgl-deep-gemm.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sgl-fa3.Dockerfile :L1-L25](../../../../OSS/sglang/docker/sgl-fa3.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sgl-flash-mla.Dockerfile :L1-L25](../../../../OSS/sglang/docker/sgl-flash-mla.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/sgl-router.Dockerfile :L1-L25](../../../../OSS/sglang/docker/sgl-router.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/xeon.Dockerfile :L1-L25](../../../../OSS/sglang/docker/xeon.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docker/xpu.Dockerfile :L1-L25](../../../../OSS/sglang/docker/xpu.Dockerfile#L1-L25) | .Dockerfile | .dockerfile file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
