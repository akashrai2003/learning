# Backends / Nxp / Backend Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/nxp/backend` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/nxp/backend/custom_delegation_options.py#L11`](../../../../OSS/executorch/backends/nxp/backend/custom_delegation_options.py#L11) | The class allows the user to specify details which affect which nodes will be delegated. **Symbols:** `CustomDelegationOptions` (L11). |
| [`backends/nxp/backend/data_format.py#L14`](../../../../OSS/executorch/backends/nxp/backend/data_format.py#L14) | Python module: DataFormat, is_channels_first, is_channels_last, convert_executorch_format_to_neutron. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `DataFormat` (L14), `is_channels_first` (L35), `is_channels_last` (L38), `convert_executorch_format_to_neutron` (L42). |
| [`backends/nxp/backend/edge_helper.py#L61`](../../../../OSS/executorch/backends/nxp/backend/edge_helper.py#L61) | Return the input tensor of 'node' at index 'input_index', or None if the node doesn't have that input. **Symbols:** `input_tensor` (L61), `output_tensor` (L68), `tensor_rank` (L72), `input_rank` (L76), `input_tensor_safe` (L80), `node_is_static_tensor` (L94), `node_is_effectively_static_tensor` (L103), `weights_are_effectively_static` (L120). |
| [`backends/nxp/backend/edge_program_converter.py#L77`](../../../../OSS/executorch/backends/nxp/backend/edge_program_converter.py#L77) | Converter from convertion of ExportedProgram in Edge dialect to IR (TFLite Flatbuffers). **Symbols:** `EdgeProgramToIRConverter` (L77), `__init__` (L86), `convert_program` (L89), `append_placeholders_and_tensors` (L147), `_process_nodes` (L173), `map_inputs_to_parameters` (L235), `map_nodes_to_dim_order` (L286), `build_conversion_context` (L301). |
| [`backends/nxp/backend/graph_utils.py#L28`](../../../../OSS/executorch/backends/nxp/backend/graph_utils.py#L28) | Checks if Clamp/ReLU/HardTanh is preserved under quantization and did **Symbols:** `is_op_node` (L28), `is_batch_norm` (L43), `get_output_shape` (L47), `is_clamp_preserved_under_quantization` (L58). |
| [`backends/nxp/backend/neutron_compiler_manager.py#L37`](../../../../OSS/executorch/backends/nxp/backend/neutron_compiler_manager.py#L37) | Build a CompilationContext from a plain dict of options. **Symbols:** `_build_compilation_context` (L37), `compile_unsafe` (L63), `NeutronCompilerManager` (L88), `__init__` (L94), `_rename_partition_kernel_selection_file` (L101), `get_compiler` (L108), `get_library_utils` (L111), `verify_target` (L114). |
| [`backends/nxp/backend/neutron_map.py#L69`](../../../../OSS/executorch/backends/nxp/backend/neutron_map.py#L69) | Parse a tensor-list string and return the tensor names. **Symbols:** `Node` (L69), `SubgraphInfo` (L77), `get_tensors_name` (L89), `extract_tensor_kinds` (L94), `filter_dynamic` (L105), `tensors_match` (L116), `count_tensor_matches` (L138), `NeutronMap` (L143). |
| [`backends/nxp/backend/neutron_operator_support.py#L11`](../../../../OSS/executorch/backends/nxp/backend/neutron_operator_support.py#L11) | This function determines if the current NeutronSoftware properly supports a `Transpose` operator with given **Symbols:** `is_tensor_invariant_permutation` (L11), `input_dim_is_not_one` (L14), `transposition_is_supported_on_neutron` (L22), `activation_supported_on_target` (L40). |
| [`backends/nxp/backend/neutron_target_spec.py#L19`](../../../../OSS/executorch/backends/nxp/backend/neutron_target_spec.py#L19) | Abstract base class describing target specific capabilities of a Neutron NPU. **Symbols:** `NeutronHWVersion` (L19), `TargetInfo` (L24), `is_supported_fused_activation__aten` (L34), `is_supported_fused_activation__edge` (L40), `is_fusable_conv_or_linear__aten` (L46), `is_fusable_conv_or_linear__edge` (L52), `NeutronSTargetInfo` (L57), `is_supported_fused_activation__aten` (L64). |
| [`backends/nxp/backend/node_format_inference.py#L45`](../../../../OSS/executorch/backends/nxp/backend/node_format_inference.py#L45) | Python module: NodeFormatInference, __init__, identify_node_formats, _infer_format_of_nodes, _infer_format_based_on_io_ranks, _match_formats_of_nodes. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `NodeFormatInference` (L45), `__init__` (L89), `identify_node_formats` (L113), `_infer_format_of_nodes` (L133), `_infer_format_based_on_io_ranks` (L195), `_match_formats_of_nodes` (L218), `_assign_format_to_node` (L237), `_get_node_op_type` (L256). |
| [`backends/nxp/backend/ops_aliases.py#L1`](../../../../OSS/executorch/backends/nxp/backend/ops_aliases.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
