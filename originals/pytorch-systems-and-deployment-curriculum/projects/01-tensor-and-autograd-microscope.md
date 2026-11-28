# Project 01 — Tensor and Autograd Microscope

**Window:** Weeks 4–11 · **Prerequisites:** Modules 01–10

Build a small executable laboratory that makes PyTorch tensor semantics visible
and falsifiable. This is not a NumPy tutorial. Its value is the ability to
predict what PyTorch will do before execution and to distinguish storage,
metadata, device scheduling, and differentiation behavior.

## Required experiments

- Storage offsets, sizes, strides, views, reshapes, transposes, contiguity, and
  aliasing; include both safe and unsafe-looking cases with assertions.
- Broadcasting, advanced indexing, `einsum`, and in-place mutation, each with a
  shape table and a property test.
- CPU/CUDA transfers, pinned-memory input staging, stream ordering, and an
  explicit synchronization experiment. State what timing is invalid without a
  synchronize boundary.
- A scalar or tiny-tensor reverse-mode autograd reference, then compare it to
  `torch.autograd.grad`, `gradcheck`, `no_grad`, and `inference_mode` behavior.
- Deliberate errors: a version-counter/in-place-autograd failure, a non-leaf
  gradient surprise, a dtype accumulation error, and a view/contiguity failure.

## Deliverables

1. A `pytest` suite organized by semantic contract, not just API name.
2. A one-page storage/alias model, an autograd graph diagram, and a table of
   operations that return views versus materialized tensors for the cases you
   tested.
3. A short profiler trace contrasting CPU time, GPU time, and asynchronous
   enqueue time.
4. A source-walk note for one relevant PyTorch test or implementation path.

## Mastery gate

Given an unfamiliar short tensor program, annotate shape, stride, aliasing,
leaf/gradient status, and expected synchronization behavior by hand; then write
a test that checks the prediction. Explain one case where `reshape` does not
have the same storage consequence as the mental shortcut “it is just a view.”

**Inference bridge:** Inference modules 03, 04, and 36. This project is the
foundation for understanding KV-cache layout, attention transposes, and kernel
memory access later.

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [pytorch/torch/_tensor.py:L98-L124](../../../../OSS/pytorch/torch/_tensor.py#L98-L124) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_tensor.py#L98-L124).
  **What to learn here:** Use the Python Tensor wrapper and native dispatch boundary to trace one operation from method call to result.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [PyTorch](../../../oss-repo-guides/pytorch/README.md)
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../../../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
