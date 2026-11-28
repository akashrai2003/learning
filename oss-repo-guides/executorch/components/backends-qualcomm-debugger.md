# Backends / Qualcomm / Debugger

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `backends/qualcomm/debugger` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/debugger/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/debugger/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/debugger/README.md#L301`](../../../../OSS/executorch/backends/qualcomm/debugger/README.md#L301) | Users choose one prepare mode before exporting the `.pte`: **Symbols:** `validate_intermediate_tensor` (L301), `MyComparator` (L349), `__init__` (L350), `metric_name` (L354), `is_valid_score` (L357), `element_compare` (L360). |
| [`backends/qualcomm/debugger/assets/qairt_visualizer_demo.png`](../../../../OSS/executorch/backends/qualcomm/debugger/assets/qairt_visualizer_demo.png) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`backends/qualcomm/debugger/format_outputs.py#L35`](../../../../OSS/executorch/backends/qualcomm/debugger/format_outputs.py#L35) | Python module: typename, get_scale_zero_point, get_pytorch_layout_info, export_svg, get_node_style, export_csv. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `typename` (L35), `get_scale_zero_point` (L51), `get_pytorch_layout_info` (L67), `export_svg` (L76), `get_node_style` (L83), `export_csv` (L173). |
| [`backends/qualcomm/debugger/qcom_numerical_comparator_base.py#L32`](../../../../OSS/executorch/backends/qualcomm/debugger/qcom_numerical_comparator_base.py#L32) | Base class for Qualcomm numerical comparators. **Symbols:** `NodeMetaInfo` (L32), `QcomNumericalComparatorBase` (L39), `__init_subclass__` (L50), `__init__` (L58), `metric_name` (L63), `is_valid_score` (L73), `preprocessing` (L86), `_preprocess_tensor` (L90). |
| [`backends/qualcomm/debugger/qcom_numerical_comparator_sample.py#L22`](../../../../OSS/executorch/backends/qualcomm/debugger/qcom_numerical_comparator_sample.py#L22) | Mean Squared Error comparator for Qualcomm intermediate outputs. **Symbols:** `QcomMSEComparator` (L22), `__init__` (L25), `metric_name` (L29), `is_valid_score` (L32), `element_compare` (L35), `QcomCosineSimilarityComparator` (L41), `__init__` (L44), `metric_name` (L48). |
| [`backends/qualcomm/debugger/qnn_intermediate_debugger.py#L20`](../../../../OSS/executorch/backends/qualcomm/debugger/qnn_intermediate_debugger.py#L20) | This is a debugger tool capable of retrieving intermediate results for CPU edge EP. **Symbols:** `OutputFormat` (L20), `QNNIntermediateDebugger` (L25), `__init__` (L30), `set_edge_ep` (L38), `set_etrecord_file_path` (L41), `setup_inspector` (L44), `create_comparator` (L52), `generate_results` (L63). |
| [`backends/qualcomm/debugger/utils.py#L28`](../../../../OSS/executorch/backends/qualcomm/debugger/utils.py#L28) | Files emitted for one HTP optrace/hextimate run. **Symbols:** `DrawGraph` (L28), `__init__` (L29), `dfs_add_edges` (L44), `get_dot_graph` (L54), `get_node` (L70), `add_node` (L98), `to_excel` (L161), `draw` (L184). |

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

**Coverage ledger:** 8 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
