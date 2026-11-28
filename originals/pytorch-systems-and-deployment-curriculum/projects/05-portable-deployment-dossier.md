# Project 05 — Portable Deployment Dossier

**Window:** Weeks 32–41 · **Prerequisites:** Modules 51–58

Take one validated model component or compact model from the earlier projects
and produce a deployment dossier instead of a collection of conversion commands.
The essential question is: *what executable contract is preserved for which
future inputs and target runtime?*

## Required artifact path

- Eager PyTorch reference and a fixed/dynamic input contract.
- `torch.export` artifact with explicitly stated range/shape constraints.
- ONNX artifact and ONNX Runtime execution; inspect nodes/providers and test
  parity across representative inputs.
- Choose **one** target branch: Torch-TensorRT/TensorRT on NVIDIA, AOTInductor
  native packaging, or ExecuTorch on an actual/emulated edge target.
- Document unsupported operators, graph partition/fallbacks, runtime libraries,
  artifact serialization format, and cold versus warm behavior.

## Evidence matrix

For each route, report artifact size, export/build time, load time, peak memory,
steady-state latency/throughput, output/task parity, precision, dynamic-shape
coverage, hardware/runtime versions, and limitations. A route that fails
cleanly with a useful diagnosis is still a valid result.

## Mastery gate

Given a new input shape or a minor model refactor, predict whether each artifact
should accept it and why. If it fails, localize the boundary: program capture,
operator translation, engine profile, execution provider, delegate partition,
or runtime ABI.

**Inference bridge:** Inference 28, 42, and 44. Pair TensorRT-LLM investigation
with vLLM/SGLang source work rather than using benchmark headlines as the sole
comparison.

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [executorch/exir/program/_program.py:L442-L468](../../../../OSS/executorch/exir/program/_program.py#L442-L468) · [pinned upstream `48afcd7b824e`](https://github.com/pytorch/executorch/blob/48afcd7b824eb6e1a8e82c5916699c9a0812fa28/exir/program/_program.py#L442-L468).
  **What to learn here:** Follow the exported program through lowering and runtime loading; record which operators are delegated and which remain portable.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [ExecuTorch](../../../oss-repo-guides/executorch/README.md)
- [Exir / Program](../../../oss-repo-guides/executorch/components/exir-program.md) — explains the 1 source file linked from this page as part of its full component ledger of 8 tracked files.
