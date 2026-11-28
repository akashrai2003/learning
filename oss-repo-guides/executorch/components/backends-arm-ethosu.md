# Backends / Arm / Ethosu

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 5

## Component responsibility

This study unit covers `backends/arm/ethosu` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### Ethos-U adds target-specific constraints on top of the ARM graph route

[`EthosUPartitioner`](../../../../OSS/executorch/backends/arm/ethosu/partitioner.py#L16-L25) specializes the ARM TOSA partitioner for Ethos-U support. It constrains graph regions to the target accelerator's operator, quantization and memory capabilities, while portable operations may remain outside the delegate. The wider route includes ARM passes, TOSA lowering/compiler preparation, delegate serialization, the Ethos-U runtime interface and a linker/application setup that fits embedded memory.

Read this page with [`TOSA partitioning`](backends-arm-tosa.md), [`ARM runtime`](backends-arm-runtime.md), and [`memory manager`](runtime-executor.md). Keep model-level accuracy, graph partition success, compiler acceptance and target execution as distinct gates. Scratch, arena allocation, tensor alignment and external weight placement are practical correctness constraints for MCU-class devices, not just performance tuning.

**Exercise:** trace one small supported graph in the ARM tests. Record the input quantization, partition boundary, TOSA lowering, compiler artifact, runtime initialization and required memory arenas. For unsupported ops, show whether the portable fallback is actually built into the selected embedded binary.

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/ethosu/__init__.py#L1`](../../../../OSS/executorch/backends/arm/ethosu/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/arm/ethosu/backend.py#L37`](../../../../OSS/executorch/backends/arm/ethosu/backend.py#L37) | Ahead-of-time Arm Ethos-U backend built on the shared TOSA pipeline. **Symbols:** `EthosUBackend` (L37), `_compile_tosa_flatbuffer` (L46), `preprocess` (L92). |
| [`backends/arm/ethosu/compile_spec.py#L16`](../../../../OSS/executorch/backends/arm/ethosu/compile_spec.py#L16) | Placement tags for external Vela command and weight data. **Symbols:** `VelaExternalBlockPlacements` (L16), `__post_init__` (L32), `to_block_placements` (L42), `EthosUCompileSpec` (L54), `_default_system_config_and_memory_mode` (L86), `_build_compiler_flags` (L116), `_tosa_spec_for_target` (L137), `__init__` (L147). |
| [`backends/arm/ethosu/parse_delegate_metadata.py#L26`](../../../../OSS/executorch/backends/arm/ethosu/parse_delegate_metadata.py#L26) | Decode experimental Ethos-U PMU metadata from ETDump profile events. **Symbols:** `EthosUProduct` (L26), `EthosUPlatform` (L34), `EthosUPmuEvent` (L41), `EthosUPmuCounter` (L274), `EthosUPmuProfileEvent` (L283), `parse_pmu_profile_event` (L296), `_parse_pmu_profile_event_v1` (L328), `_parse_linux_device_path` (L379). |
| [`backends/arm/ethosu/partitioner.py#L16`](../../../../OSS/executorch/backends/arm/ethosu/partitioner.py#L16) | Partitions subgraphs supported by the Arm Ethos-U backend. **Symbols:** `EthosUPartitioner` (L16), `__init__` (L25). |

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

**Coverage ledger:** 5 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
