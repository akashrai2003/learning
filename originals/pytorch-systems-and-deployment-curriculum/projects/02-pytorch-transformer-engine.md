# Project 02 — PyTorch Transformer Engine

**Window:** Weeks 10–15 · **Prerequisites:** Modules 11–24 and Inference 06–12

Implement and train a compact decoder-only Transformer in idiomatic PyTorch,
then evolve it into a controlled inference laboratory. The target is not model
quality at scale. The target is a transparent reference with enough real
structure to expose state, precision, attention, caching, compilation, and
quantization questions.

## Required scope

- Token embedding, positional mechanism (preferably RoPE), normalization,
  residual wiring, causal attention, MLP, logits, loss, optimizer state, and
  checkpointing.
- A shape-aware attention test suite including masks, batch/sequence variation,
  numerical stability, and output parity with an intentionally simple oracle.
- A decode path with a clear KV-cache layout; compare uncached and cached
  generation while separating first-token/prefill from steady-state decode.
- Eager and `torch.compile` variants with graph count, guard/recompile evidence,
  correctness tolerances, and timing methodology.
- One fine-tuning or adaptation experiment via a small torchtune-compatible
  component/recipe, if model format and hardware make it reasonable.
- One low-bit or AMP experiment, with task/sequence-output parity and no claim
  that a weight reduction automatically accelerates end-to-end generation.

## Deliverables

Architecture dossier, state-dict schema, training/restart instructions,
attention/KV-cache diagrams, profiler traces, benchmark matrix, and a source
walk comparing the reference to a production model implementation.

## Mastery gate

Starting from a failed output-parity test, isolate whether the fault comes from
mask construction, layout, cache indexing, dtype/accumulation, model state, or
compiler behavior. Defend the diagnosis with a minimal test—not only a larger
run.

**Inference bridge:** This is the executable counterpart to Inference 06–12 and
29–34. Keep it as the oracle before adopting paged attention, specialized
kernels, or a production serving runtime.

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [pytorch/torch/nn/modules/transformer.py:L659-L685](../../../../OSS/pytorch/torch/nn/modules/transformer.py#L659-L685) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/transformer.py#L659-L685).
  **What to learn here:** Compare your block’s forward graph and tensor contracts with this framework implementation.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [PyTorch](../../../oss-repo-guides/pytorch/README.md)
- [Component 085: torch / masked, monitor, mps, mtia, more](../../../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
