# Docker

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 23

## Component responsibility

This component groups related repository support, documentation, examples, build, dependency, or test assets. Identify its owner and consumers, then connect it to the runtime/documentation/test path it supports.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docker/README.md`#L1](../../../../OSS/transformers/docker/README.md#L1) | In this folder you will find various docker files, and some subfolders. **Headings:** `Dockers for `transformers`` (L1). |
| [`docker/ci-base.dockerfile`#L1](../../../../OSS/transformers/docker/ci-base.dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/consistency.dockerfile`#L1](../../../../OSS/transformers/docker/consistency.dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/custom-tokenizers.dockerfile`#L1](../../../../OSS/transformers/docker/custom-tokenizers.dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/docker-bake.hcl`#L1](../../../../OSS/transformers/docker/docker-bake.hcl#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/exotic-models.dockerfile`#L1](../../../../OSS/transformers/docker/exotic-models.dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/gpu-common/check-torch.sh`#L1](../../../../OSS/transformers/docker/gpu-common/check-torch.sh#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/gpu-common/finish-transformers-install.sh`#L1](../../../../OSS/transformers/docker/gpu-common/finish-transformers-install.sh#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/gpu-common/install-python.sh`#L1](../../../../OSS/transformers/docker/gpu-common/install-python.sh#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/quality.dockerfile`#L1](../../../../OSS/transformers/docker/quality.dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/torch-light.dockerfile`#L1](../../../../OSS/transformers/docker/torch-light.dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-all-latest-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-all-latest-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-doc-builder/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-doc-builder/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-intel-cpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-intel-cpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-amd-gpu-gfx1151/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-amd-gpu-gfx1151/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-amd-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-amd-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-deepspeed-amd-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-deepspeed-amd-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-deepspeed-latest-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-deepspeed-latest-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-deepspeed-nightly-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-deepspeed-nightly-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-pytorch-xpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-pytorch-xpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`docker/transformers-quantization-latest-gpu/Dockerfile`#L1](../../../../OSS/transformers/docker/transformers-quantization-latest-gpu/Dockerfile#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 23 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
