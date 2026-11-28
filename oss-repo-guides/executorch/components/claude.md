# .Claude

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 28

## Component responsibility

This study unit covers `.claude` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`.claude/backends.md#L1`](../../../../OSS/executorch/.claude/backends.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/faq.md#L1`](../../../../OSS/executorch/.claude/faq.md#L1) | Error codes defined in `runtime/core/error.h`. |
| [`.claude/llm-export.md#L1`](../../../../OSS/executorch/.claude/llm-export.md#L1) | Llama 2/3/3.1/3.2, Qwen 2.5/3, Phi 3.5/4-mini, SmolLM2 |
| [`.claude/quantization.md#L1`](../../../../OSS/executorch/.claude/quantization.md#L1) | \| Backend \| Quantizer \| |
| [`.claude/runtime-api.md#L1`](../../../../OSS/executorch/.claude/runtime-api.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/settings.json#L1`](../../../../OSS/executorch/.claude/settings.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`.claude/skills/arm/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/arm/SKILL.md#L1) | The Arm VGF backend targets Arm Mali GPU with Neural Engine technology(NX). The |
| [`.claude/skills/binary-size/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/binary-size/SKILL.md#L1) | Ask the user where the executorch repo is. |
| [`.claude/skills/building/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/building/SKILL.md#L1) | eval "$(conda shell.bash hook 2>/dev/null)" |
| [`.claude/skills/cortex-m/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/cortex-m/SKILL.md#L1) | # lowering either fails or silently falls back to portable float kernels. |
| [`.claude/skills/executorch-kb/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/executorch-kb/SKILL.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/skills/export/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/export/SKILL.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/skills/export/guides/torch-export.md#L252`](../../../../OSS/executorch/.claude/skills/export/guides/torch-export.md#L252) | @torch.library.register_fake("mylib::custom_nonzero") **Symbols:** `_linear_decomp` (L252), `forward` (L289), `cond_fn` (L390), `body_fn` (L393), `combine_fn` (L419), `forward` (L540), `_` (L556), `_` (L561). |
| [`.claude/skills/pr-review/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/pr-review/SKILL.md#L1) | gh pr view <PR_NUMBER> --json title,body,author,baseRefName,headRefName,files,additions,deletions,commits |
| [`.claude/skills/pr-review/review-checklist.md#L1`](../../../../OSS/executorch/.claude/skills/pr-review/review-checklist.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/skills/profile/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/profile/SKILL.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/skills/qualcomm/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/qualcomm/SKILL.md#L1) | ./backends/qualcomm/scripts/build.sh |
| [`.claude/skills/qualcomm/buck_parity.md#L1`](../../../../OSS/executorch/.claude/skills/qualcomm/buck_parity.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/skills/qualcomm/custom_op_enablement.md#L1`](../../../../OSS/executorch/.claude/skills/qualcomm/custom_op_enablement.md#L1) | backends/qualcomm/scripts/sign_library.sh --lpai_arch v6 \ |
| [`.claude/skills/qualcomm/lowering_export.md#L1`](../../../../OSS/executorch/.claude/skills/qualcomm/lowering_export.md#L1) | m = torch.export.export(model.eval(), example_inputs, strict=True).module() |
| [`.claude/skills/qualcomm/model_enablement.md#L67`](../../../../OSS/executorch/.claude/skills/qualcomm/model_enablement.md#L67) | Documentation contract or workflow; connect its guidance to the implementation, example and test. **Symbols:** `test_qnn_backend_my_model` (L67). |
| [`.claude/skills/qualcomm/new_op_development.md#L31`](../../../../OSS/executorch/.claude/skills/qualcomm/new_op_development.md#L31) | **Ref:** `_passes/decompose_linalg_vector_norm.py`. Write a `torch.nn.Module`, export, merge graph via `merge_decomposed_graph`. Simple but may produce unexpected ops. **Symbols:** `OpMyOp` (L31), `MyOpVisitor` (L41), `define_node` (L44), `MyOp` (L82), `ScatterElements` (L100), `annotate` (L102), `MyOp` (L125), `__init__` (L126). |
| [`.claude/skills/qualcomm/qnn_intermediate_debugger.md#L201`](../../../../OSS/executorch/.claude/skills/qualcomm/qnn_intermediate_debugger.md#L201) | Documentation contract or workflow; connect its guidance to the implementation, example and test. **Symbols:** `_to_tensor_list` (L201). |
| [`.claude/skills/setup/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/setup/SKILL.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/skills/zephyr/SKILL.md#L1`](../../../../OSS/executorch/.claude/skills/zephyr/SKILL.md#L1) | cp /path/to/your/executorch/zephyr/executorch.yaml zephyr/submanifests/ |
| [`.claude/skills/zephyr/board_bringup.md#L1`](../../../../OSS/executorch/.claude/skills/zephyr/board_bringup.md#L1) | CONFIG_ETHOS_U=y |
| [`.claude/skills/zephyr/memory_debugging.md#L1`](../../../../OSS/executorch/.claude/skills/zephyr/memory_debugging.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`.claude/tokenizers.md#L1`](../../../../OSS/executorch/.claude/tokenizers.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 28 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
