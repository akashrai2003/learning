# Exir / Emit

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `exir/emit` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### The emitter turns graph values into indexed runtime instructions

The [`_Emitter`](../../../../OSS/executorch/exir/emit/_emitter.py#L105-L224) tracks program-wide state, value specifications and runtime indices; it interprets FX nodes and emits operator/delegate/control-flow instructions. Follow [`_get_allocation_info`](../../../../OSS/executorch/exir/emit/_emitter.py#L367-L475) for tensor placement and constant handling, [`_emit_delegate`](../../../../OSS/executorch/exir/emit/_emitter.py#L1475-L1612) for delegated calls, and [`_emit_operator`](../../../../OSS/executorch/exir/emit/_emitter.py#L1613-L1745) for operator names and argument values. The result is an in-memory program representation consumed by [serialization](exir-serialize.md).

This is where compile-time graph structure becomes an execution plan: values get stable indices; live tensors receive planned buffers; constants may move to named/external data; delegate data/specs receive references; control flow is represented as nested instruction data. Debug handles and delegate maps support correlating runtime output with source graph nodes. Any mismatch between value index, type metadata, allocation size or serialized instruction arguments can surface much later as a target runtime failure.

**Exercise:** choose a small two-op exported graph. Map each placeholder, intermediate and output to a value-table index; record which buffers are planned, which are constants, and the instruction order. Then compare the emitted plan with the result of `Method::execute` in the [runtime guide](runtime-executor.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/emit/BUCK#L1`](../../../../OSS/executorch/exir/emit/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/emit/__init__.py#L1`](../../../../OSS/executorch/exir/emit/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/emit/_emit_program.py#L31`](../../../../OSS/executorch/exir/emit/_emit_program.py#L31) | The outputs of program emission. Contains the executorch program object as well as **Symbols:** `EmitterOutput` (L31), `_remove_non_user_outputs` (L66), `_get_training_metadata` (L95), `_external_constant_fingerprint` (L121), `_external_constants_match` (L142), `_plan_external_constant_names` (L159), `emit_program` (L193). |
| [`exir/emit/_emitter.py#L105`](../../../../OSS/executorch/exir/emit/_emitter.py#L105) | Takes an ExportedArtifact, or a collection of ExportedArtifacts, in execution dialect, and turns **Symbols:** `_ProgramState` (L105), `_EmitterState` (L145), `spec2id` (L168), `_AbstractValue` (L175), `_Emitter` (L224), `__init__` (L231), `_emit_node_specific_error` (L273), `_internal_assert_emitter` (L280). |
| [`exir/emit/test/BUCK#L1`](../../../../OSS/executorch/exir/emit/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`exir/emit/test/test_emit.py#L78`](../../../../OSS/executorch/exir/emit/test/test_emit.py#L78) | Test/support file: WrapperModule, __init__, forward, patch_forward, TestEmit. Read the fixture, assertion and implementation contract together. **Symbols:** `WrapperModule` (L78), `__init__` (L79), `forward` (L83), `patch_forward` (L88), `TestEmit` (L107), `setUpClass` (L109), `setUp` (L112), `check_tensor_buffer_loc` (L115). |
| [`exir/emit/test/test_emit_constants.py#L24`](../../../../OSS/executorch/exir/emit/test/test_emit_constants.py#L24) | Test/support file: TestEmitConstants, make_emitter, test_scalar_types_and_signed_int64, test_literal_lists_and_element_references, test_serialized_signed_int64. Read the fixture, assertion and implementation contract together. **Symbols:** `TestEmitConstants` (L24), `make_emitter` (L25), `test_scalar_types_and_signed_int64` (L37), `test_literal_lists_and_element_references` (L53), `test_serialized_signed_int64` (L77), `Model` (L78), `forward` (L79), `test_dynamic_lists_preserve_mutable_elements` (L95). |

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

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
