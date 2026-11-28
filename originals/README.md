# Original source library

The four directories below were moved together from the parent `learning/` directory on 22 October 2026. The archive contains 250 files, including the hidden `.zip`. PyTorch and inference modules, edge weeks and code-bearing project briefs now link local line ranges to repo-specific component explanations; the combined weekly plans also link those component guides for their assigned readings. The manifest retains the archived checksums and records the text prefix before each added section. This index is new.

| Original pack | Contents | Role in the combined plan |
|---|---|---|
| [AI career acceleration](ai-career-acceleration/README.md) | 16-week career plan, guides and trackers | Early applications/interviews, evidence and contribution habits |
| [Edge inference roadmap](edge-inference-roadmap/README.md) | 24-week C++/Android/edge curriculum | C++ foundations, ownership, native interfaces and later mobile deployment |
| [Inference engineering](inference-engineering-curriculum/README.md) | 48 concept modules and six projects | Model math, quantization, kernels, caches, scheduling and runtimes |
| [PyTorch systems and deployment](pytorch-systems-and-deployment-curriculum/README.md) | 62 modules and six projects | Tensor/autograd semantics, framework/compiler behavior, distributed and export paths |

Use the [combined roadmap](../README.md) for pacing and [coverage map](../COVERAGE.md) for topic placement. The original schedules and full exercises remain intact as optional depth. Original career research, model support and API links are dated snapshots, not current guarantees.

The [manifest](../ORIGINALS_MANIFEST.json) maps each old path to its archived path and checksum. The source-map additions use the existing directory structure, so moving these directories requires updating both curriculum links and local source-walk links.

## Code-to-theory source links

Use the [local OSS source map](../OSS_SOURCE_MAP.md) for commit-pinned repository links and reading instructions. Each code-bearing reading links from its source slice to one or more component guides, which group related files and explain their callers, tests and contracts. The [39-week plans](../WEEK_INDEX.md) collect the component guides attached to both their direct code entries and assigned original readings. See the [OSS guide index](../oss-repo-guides/README.md) for each repository's architecture and component directory.

| Curriculum | Repository guides |
|---|---|
| [Inference engineering](inference-engineering-curriculum/README.md) | [vLLM](../oss-repo-guides/vllm/README.md), [SGLang](../oss-repo-guides/sglang/README.md), [llama.cpp](../oss-repo-guides/llama.cpp/README.md), [Strata](../oss-repo-guides/Strata/README.md), [Basalt](../oss-repo-guides/basalt/README.md) |
| [PyTorch systems and deployment](pytorch-systems-and-deployment-curriculum/README.md) | [PyTorch](../oss-repo-guides/pytorch/README.md), [Transformers](../oss-repo-guides/transformers/README.md), [ExecuTorch](../oss-repo-guides/executorch/README.md), plus the serving/runtime comparisons in vLLM and SGLang |
| [Edge inference roadmap](edge-inference-roadmap/README.md) | [ExecuTorch](../oss-repo-guides/executorch/README.md), [GenieX](../oss-repo-guides/GenieX/README.md), [llama.cpp](../oss-repo-guides/llama.cpp/README.md) |
