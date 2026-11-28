# Project 03 — Optimization Workbench and Custom Operator

**Window:** Weeks 12–25 · **Prerequisites:** Modules 18, 22–42

Choose one hot, well-defined operation from the Transformer project—a linear
epilogue, normalization, RoPE application, small attention subroutine, or
quantization primitive—and build a stack of increasingly integrated versions.

## Required ladder

1. Eager reference with a test oracle and representative shape distribution.
2. PyTorch composition baseline and profiler/roofline hypothesis.
3. FX/`torch.compile` inspection: graph breaks, guards, generated code/trace,
   and a statement of what bottleneck remains.
4. Triton or CUDA implementation with numeric parity, adversarial shapes, and
   performance evidence.
5. A compiler-aware custom-op boundary: schema, fake/meta behavior,
   `torch.library.opcheck`, autograd policy, and export/compile behavior.
6. Native-build dossier: toolchain, architecture flags, cache/build location,
   ABI, logs, peak host RAM, and a clean-environment rerun.

## Required comparisons

Report latency distribution, throughput, peak memory, compile/build time,
correctness tolerance, graph coverage, and unsupported/fallback cases. At least
one test must intentionally exercise a non-contiguous input, dynamic-size case,
or dtype edge that breaks a naive implementation.

## Mastery gate

Explain why your optimized form is legal under the operator contract and why it
is faster for the measured shapes. If it is not faster, state the actual
bottleneck and preserve the negative result. A correct non-speedup is stronger
evidence than a misleading cherry-picked speedup.

**Inference bridge:** Inference 35–44. Module 40's resource-bounded SM120 build
exercise is a mandatory part of the dossier.

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Project source entry points

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [pytorch/torch/_inductor/compile_fx.py:L1040-L1066](../../../../OSS/pytorch/torch/_inductor/compile_fx.py#L1040-L1066) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/compile_fx.py#L1040-L1066).
  **What to learn here:** Trace the compiler path before interpreting a speed change; preserve eager parity and benchmark the same compiled workload.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [PyTorch](../../../oss-repo-guides/pytorch/README.md)
- [Component 089: torch/_inductor / direct files, analysis, autoheuristic, codegen, more](../../../oss-repo-guides/pytorch/components/089-torch-inductor-direct-files-analysis-autoheuristic-codegen-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 299 tracked files.
