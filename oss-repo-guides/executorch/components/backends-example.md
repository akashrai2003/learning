# Backends / Example

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 24

## Component responsibility

This study unit covers `backends/example` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### The example backend demonstrates the complete delegate seam

This small backend is the best place to see the partitioner and compiler contract without starting with a vendor SDK. [`ExamplePartitioner`](../../../../OSS/executorch/backends/example/example_partitioner.py#L28-L88) discovers supported add/mul patterns, tags FX nodes and includes required quantize/dequantize boundaries. [`ExampleBackend.preprocess`](../../../../OSS/executorch/backends/example/example_backend.py#L26-L41) copies the subgraph, applies backend passes and returns processed bytes. EXIR turns the tagged region into a delegate call; runtime then looks up the matching backend ID and invokes a target-side implementation.

The example output is a graph-text payload, so it is pedagogical rather than a production compiler. Its value is showing the data/control flow: support policy → tags/specs → extracted subgraph → preprocessing → serialized delegate data → runtime registration/handle. The tests exercise how partitioning interacts with conversion and delegation; read their expected graph and outputs beside these two classes.

**Exercise:** add a hypothetical op to the backend's support patterns. State constraints first; decide whether the portable graph can execute unsupported cases; list required preprocess output and runtime validation. Compare the generic API in [EXIR backend](exir-backend.md) with the runtime ABI in [runtime/backend](runtime-backend.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/example/BUCK#L1`](../../../../OSS/executorch/backends/example/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/example/README.md#L1`](../../../../OSS/executorch/backends/example/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/example/diagrams/delegate.png`](../../../../OSS/executorch/backends/example/diagrams/delegate.png) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`backends/example/diagrams/memory_permute.png`](../../../../OSS/executorch/backends/example/diagrams/memory_permute.png) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`backends/example/diagrams/quantize_delegate.png`](../../../../OSS/executorch/backends/example/diagrams/quantize_delegate.png) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`backends/example/example_backend.py#L26`](../../../../OSS/executorch/backends/example/example_backend.py#L26) | Python module: ExampleBackend, preprocess. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ExampleBackend` (L26), `preprocess` (L28). |
| [`backends/example/example_backend_delegate_passes/BUCK#L1`](../../../../OSS/executorch/backends/example/example_backend_delegate_passes/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/example/example_backend_delegate_passes/merge_to_dim_pass.py#L14`](../../../../OSS/executorch/backends/example/example_backend_delegate_passes/merge_to_dim_pass.py#L14) | This pass will insert to_dim ops to the pattern if satisfis requirement, like pattern_op.permuate_memory_format is set as True. **Symbols:** `MergeToDimPass` (L14), `call` (L37). |
| [`backends/example/example_backend_delegate_passes/permute_memory_formats_pass.py#L17`](../../../../OSS/executorch/backends/example/example_backend_delegate_passes/permute_memory_formats_pass.py#L17) | This pass will insert to_dim ops to the pattern if satisfis requirement, like pattern_op.permuate_memory_format is set as True. **Symbols:** `PermuteMemoryFormatsPass` (L17), `call` (L31). |
| [`backends/example/example_operators/BUCK#L1`](../../../../OSS/executorch/backends/example/example_operators/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/example/example_operators/adaptive_avg_pool2d.py#L17`](../../../../OSS/executorch/backends/example/example_operators/adaptive_avg_pool2d.py#L17) | This is what the graph of a simple adaptive_avg_pool2d op looks like: **Symbols:** `_annotate_mean` (L17), `AdaptiveAvgPool2dNode` (L42), `__init__` (L43). |
| [`backends/example/example_operators/add.py#L17`](../../../../OSS/executorch/backends/example/example_operators/add.py#L17) | This is what the graph of a simple add op looks like: **Symbols:** `_annotate_add` (L17), `AddNode` (L39), `__init__` (L40). |
| [`backends/example/example_operators/conv2d.py#L17`](../../../../OSS/executorch/backends/example/example_operators/conv2d.py#L17) | This is what the graph of a simple conv op looks like: **Symbols:** `_annotate_conv2d` (L17), `Conv2DNode` (L46), `__init__` (L47). |
| [`backends/example/example_operators/conv_relu.py#L17`](../../../../OSS/executorch/backends/example/example_operators/conv_relu.py#L17) | This is what the graph of a simple conv + relu pattern looks like: **Symbols:** `_annotate_conv_relu` (L17), `ConvReluNode` (L44), `__init__` (L45). |
| [`backends/example/example_operators/dropout.py#L17`](../../../../OSS/executorch/backends/example/example_operators/dropout.py#L17) | This is what the graph of a simple clone op looks like: **Symbols:** `_annotate_dropout` (L17), `DropOutNode` (L38), `__init__` (L39). |
| [`backends/example/example_operators/flatten.py#L17`](../../../../OSS/executorch/backends/example/example_operators/flatten.py#L17) | This is what the graph of a simple add op looks like: **Symbols:** `_annotate_flatten` (L17), `FlattenNode` (L35), `__init__` (L36). |
| [`backends/example/example_operators/linear.py#L17`](../../../../OSS/executorch/backends/example/example_operators/linear.py#L17) | This is what the graph of a simple linear op looks like: **Symbols:** `_annotate_linear` (L17), `LinearNode` (L57), `__init__` (L58). |
| [`backends/example/example_operators/op_base.py#L12`](../../../../OSS/executorch/backends/example/example_operators/op_base.py#L12) | Python module: OpBase. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `OpBase` (L12). |
| [`backends/example/example_operators/ops.py#L1`](../../../../OSS/executorch/backends/example/example_operators/ops.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/example/example_operators/utils.py#L11`](../../../../OSS/executorch/backends/example/example_operators/utils.py#L11) | Python module: _nodes_are_annotated, _annotate_nodes. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_nodes_are_annotated` (L11), `_annotate_nodes` (L23). |
| [`backends/example/example_partitioner.py#L28`](../../../../OSS/executorch/backends/example/example_partitioner.py#L28) | Partitions all add/mul nodes regardless of order **Symbols:** `ExamplePartitioner` (L28), `__init__` (L33), `DequantQuantOperatorSupport` (L37), `is_node_supported` (L38), `_partition_graph_module` (L46), `partition` (L84). |
| [`backends/example/example_quantizer.py#L25`](../../../../OSS/executorch/backends/example/example_quantizer.py#L25) | Make sure that all the users of this partiton are within the delegatable subgraph, **Symbols:** `get_uint8_tensor_spec` (L25), `ExampleQuantConfig` (L37), `check_for_outside_users` (L53), `ExampleQuantizer` (L67), `__init__` (L68), `annotate` (L82), `validate` (L103), `get_supported_operators` (L107). |
| [`backends/example/targets.bzl#L4`](../../../../OSS/executorch/backends/example/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`backends/example/test_example_delegate.py#L27`](../../../../OSS/executorch/backends/example/test_example_delegate.py#L27) | Test/support file: TestExampleDelegate, test_delegate_linear, Conv2dModule, __init__, forward. Read the fixture, assertion and implementation contract together. **Symbols:** `TestExampleDelegate` (L27), `test_delegate_linear` (L28), `Conv2dModule` (L29), `__init__` (L30), `forward` (L34), `get_example_inputs` (L38), `test_delegate_mobilenet_v2` (L74). |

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

**Coverage ledger:** 24 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
