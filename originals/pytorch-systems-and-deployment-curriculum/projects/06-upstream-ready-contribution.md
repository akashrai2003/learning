# Project 06 — Upstream-Ready Contribution

**Window:** Continuous, culminating Weeks 39–42 · **Prerequisites:** none;
Modules 59–62 formalize it

Make one contribution-sized change to PyTorch, TorchAO, torchtune, ExecuTorch,
Torch-TensorRT, vLLM, SGLang, llama.cpp, or a tightly related project. The
target is a reviewable patch—not a speculative rewrite.

## Good contribution shapes

- a minimal reproducer and regression test for a real bug;
- documentation that clarifies a versioned/deployment edge case, with a runnable
  example;
- a focused benchmark or test stabilization improvement;
- an operator/export/compile support gap with a narrow implementation and
  comprehensive contract tests;
- a model/configuration port with correctness and performance evidence.

## Required dossier

1. Issue/problem statement and owner/scope research.
2. Smallest reproducer, expected/actual behavior, and environment information.
3. Source-path map and tests inspected before editing.
4. Proposed change, alternatives rejected, and backward-compatibility risk.
5. Tests at the project’s requested granularity; benchmark if performance is
   claimed.
6. Clear commit series, PR description draft, documentation/release-note impact,
   and a response plan for review feedback.

## Mastery gate

An experienced maintainer should be able to clone the repro, understand the
contract, see why the test fails before the patch, and evaluate the change
without relying on private context. If no PR is ready, an issue-quality dossier
is still valuable; do not force an oversized patch merely to claim a merge.

See [the contribution path](../CONTRIBUTING_TO_PYTORCH.md) and the inference
course's [open-source playbook](../../inference-engineering-curriculum/OPEN_SOURCE.md).

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [pytorch/test/test_torch.py:L5184-L5210](../../../../OSS/pytorch/test/test_torch.py#L5184-L5210) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L5184-L5210).
  **What to learn here:** Anchor the proposal in a narrow invariant and the nearest regression test before changing framework behavior.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [PyTorch](../../../oss-repo-guides/pytorch/README.md)
- [Component 037: test / direct files, ao, autograd, backends, more](../../../oss-repo-guides/pytorch/components/037-test-direct-files-ao-autograd-backends-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 192 tracked files.
