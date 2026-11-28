# Kernels / Quantized

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 34

## Component responsibility

This study unit covers `kernels/quantized` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`kernels/quantized/BUCK#L1`](../../../../OSS/executorch/kernels/quantized/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/quantized/CMakeLists.txt#L1`](../../../../OSS/executorch/kernels/quantized/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/quantized/README.md#L1`](../../../../OSS/executorch/kernels/quantized/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`kernels/quantized/__init__.py#L1`](../../../../OSS/executorch/kernels/quantized/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`kernels/quantized/cpu/BUCK#L1`](../../../../OSS/executorch/kernels/quantized/cpu/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/quantized/cpu/embeddingxb.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/embeddingxb.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/embeddingxb.h#L1`](../../../../OSS/executorch/kernels/quantized/cpu/embeddingxb.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_add.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_add.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_choose_qparams.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_choose_qparams.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_dequantize.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_dequantize.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_embedding.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_embedding.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_embedding2b.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_embedding2b.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_embedding4b.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_embedding4b.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_mixed_linear.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_mixed_linear.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_mixed_mm.cpp#L1`](../../../../OSS/executorch/kernels/quantized/cpu/op_mixed_mm.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/quantized/cpu/op_quantize.cpp#L133`](../../../../OSS/executorch/kernels/quantized/cpu/op_quantize.cpp#L133) | C/C++/CUDA implementation or interface: NeonQuantizeTraits, NeonQuantizeTraits, NeonQuantizeTraits. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `NeonQuantizeTraits` (L133), `NeonQuantizeTraits` (L136), `NeonQuantizeTraits` (L154). |
| [`kernels/quantized/cpu/targets.bzl#L61`](../../../../OSS/executorch/kernels/quantized/cpu/targets.bzl#L61) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L61). |
| [`kernels/quantized/quantized.yaml#L1`](../../../../OSS/executorch/kernels/quantized/quantized.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`kernels/quantized/targets.bzl#L4`](../../../../OSS/executorch/kernels/quantized/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`kernels/quantized/test/BUCK#L1`](../../../../OSS/executorch/kernels/quantized/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_add_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_add_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_choose_qparams_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_choose_qparams_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_dequantize_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_dequantize_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_embedding2b_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_embedding2b_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_embedding4b_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_embedding4b_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_embedding_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_embedding_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/op_mixed_linear_test.cpp#L27`](../../../../OSS/executorch/kernels/quantized/test/op_mixed_linear_test.cpp#L27) | Test/support file: OpQuantizedMixedDtypeLinearTest, OpQuantizedMixedDtypeLinearTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OpQuantizedMixedDtypeLinearTest` (L27), `OpQuantizedMixedDtypeLinearTest` (L27). |
| [`kernels/quantized/test/op_mixed_mm_test.cpp#L27`](../../../../OSS/executorch/kernels/quantized/test/op_mixed_mm_test.cpp#L27) | Test/support file: OpQuantizedMixedMMTest, OpQuantizedMixedMMTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OpQuantizedMixedMMTest` (L27), `OpQuantizedMixedMMTest` (L27). |
| [`kernels/quantized/test/op_quantize_test.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/op_quantize_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/quantized_ops_aot_register.cpp#L1`](../../../../OSS/executorch/kernels/quantized/test/quantized_ops_aot_register.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/supported_features_def.yaml#L1`](../../../../OSS/executorch/kernels/quantized/test/supported_features_def.yaml#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/quantized/test/targets.bzl#L3`](../../../../OSS/executorch/kernels/quantized/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`kernels/quantized/test/test_out_variants.py#L20`](../../../../OSS/executorch/kernels/quantized/test/test_out_variants.py#L20) | Test/support file: TestOutVariants, setUp, test_add_to_out_variant, test_choose_qparams_tensor_to_out_variant, test_dequantize_per_tensor_to_out_variant. Read the fixture, assertion and implementation contract together. **Symbols:** `TestOutVariants` (L20), `setUp` (L21), `test_add_to_out_variant` (L24), `test_choose_qparams_tensor_to_out_variant` (L30), `test_dequantize_per_tensor_to_out_variant` (L38), `test_dequantize_per_tensor_tensor_to_out_variant` (L46), `test_dequantize_per_channel_to_out_variant` (L56), `test_mixed_linear_to_out_variant` (L64). |
| [`kernels/quantized/test/test_quant_dequant_per_token.py#L15`](../../../../OSS/executorch/kernels/quantized/test/test_quant_dequant_per_token.py#L15) | Test/support file: QuantizePerTokenTest, test_quantize_per_token, test_quantize_per_token_large_tensor, test_quantize_per_token_high_rank, test_quantize_per_token_dynamic. Read the fixture, assertion and implementation contract together. **Symbols:** `QuantizePerTokenTest` (L15), `test_quantize_per_token` (L17), `test_quantize_per_token_large_tensor` (L34), `test_quantize_per_token_high_rank` (L47), `test_quantize_per_token_dynamic` (L60), `test_dequantize_per_token` (L85), `test_dequantize_per_token_large_tensor` (L100), `test_dequantize_per_token_high_rank` (L113). |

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

**Coverage ledger:** 34 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
