# Tests / Models / Deepseek V32

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 3

## Component responsibility

This guide groups the tracked files owned by `tests/models/deepseek_v32` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/models/deepseek_v32/test_pp_topk.py#L20`](../../../../OSS/vllm/tests/models/deepseek_v32/test_pp_topk.py#L20) | Regression/integration test surface: _set_pp_size, TestPPSplitsLayerSharing, test_stage_boundaries, test_topk_buffers, test_empty_intermediate_tensors_follow_buffers. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_set_pp_size` (L20), `TestPPSplitsLayerSharing` (L26), `test_stage_boundaries` (L49), `test_topk_buffers` (L63), `test_empty_intermediate_tensors_follow_buffers` (L73), `_TopkReusingLayer` (L85), `__init__` (L88), `forward` (L93). |
| [`tests/models/deepseek_v32/test_sequence_parallel.py#L16`](../../../../OSS/vllm/tests/models/deepseek_v32/test_sequence_parallel.py#L16) | Regression/integration test surface: _IdentityNorm, __init__, forward, _RecordingModule, __init__. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_IdentityNorm` (L16), `__init__` (L17), `forward` (L22), `_RecordingModule` (L32), `__init__` (L33), `forward` (L37), `_RecordingProjection` (L42), `__init__` (L43). |
| [`tests/models/deepseek_v32/test_shardq_sequence_parallel.py#L21`](../../../../OSS/vllm/tests/models/deepseek_v32/test_shardq_sequence_parallel.py#L21) | Regression/integration test surface: shardq_checkpoint, shardq_mtp_checkpoint, _layout, _check_local_execution, check_rows. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `shardq_checkpoint` (L21), `shardq_mtp_checkpoint` (L75), `_layout` (L105), `_check_local_execution` (L119), `check_rows` (L128), `_observed_rows` (L156), `test_shardq_keeps_tp_weights_and_projects_local_rows` (L199). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 3 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
