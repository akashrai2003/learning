# Examples / Qualcomm / Custom Op

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 20

## Component responsibility

This study unit covers `examples/qualcomm/custom_op` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/qualcomm/custom_op/README.md#L82`](../../../../OSS/executorch/examples/qualcomm/custom_op/README.md#L82) | source $QNN_SDK_ROOT/bin/envsetup.sh **Symbols:** `mul3_impl` (L82), `mul3_out_impl` (L88), `split_custom_impl` (L98), `split_custom_out_impl` (L110). |
| [`examples/qualcomm/custom_op/custom_ops_1.py#L53`](../../../../OSS/executorch/examples/qualcomm/custom_op/custom_ops_1.py#L53) | Example of registering single output custom operator through torch library API. **Symbols:** `mul3_impl` (L53), `mul3_out_impl` (L62), `Model` (L69), `forward` (L70), `_run` (L74), `main` (L78). |
| [`examples/qualcomm/custom_op/custom_ops_2.py#L51`](../../../../OSS/executorch/examples/qualcomm/custom_op/custom_ops_2.py#L51) | Example of registering multi-output custom operator through torch library API. **Symbols:** `split_custom_impl` (L51), `split_custom_out_impl` (L65), `Model` (L74), `forward` (L75), `_run` (L80), `main` (L84). |
| [`examples/qualcomm/custom_op/custom_ops_lpai.py#L67`](../../../../OSS/executorch/examples/qualcomm/custom_op/custom_ops_lpai.py#L67) | Example of registering a custom operator for the LPAI (eNPU) backend. **Symbols:** `mul3_impl` (L67), `mul3_out_impl` (L76), `Model` (L98), `forward` (L99), `_assert_custom_op_delegated` (L103), `_run` (L143), `_sign_op_package` (L147), `main` (L190). |
| [`examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/Makefile#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/Makefile#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/config/example_op_package_htp.xml#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/config/example_op_package_htp.xml#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/src/ExampleOpPackageInterface.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/src/ExampleOpPackageInterface.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/src/ops/ExampleCustomOp.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp/ExampleOpPackage/src/ops/ExampleCustomOp.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/Makefile#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/Makefile#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/config/split_custom_op_package.xml#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/config/split_custom_op_package.xml#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/src/SplitCustomOpPackageInterface.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/src/SplitCustomOpPackageInterface.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/src/ops/SplitCustomOp.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_htp_multi_output/SplitCustomOpPackage/src/ops/SplitCustomOp.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/.gitignore#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/.gitignore#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/Makefile#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/Makefile#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/config/example_op_package_lpai.xml#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/config/example_op_package_lpai.xml#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/makefiles/Makefile.hexagon-v79#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/makefiles/Makefile.hexagon-v79#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/makefiles/Makefile.linux-x86_64#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/makefiles/Makefile.linux-x86_64#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ExampleLpaiOpPackageInterface.c#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ExampleLpaiOpPackageInterface.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ops/ExampleCustomOp_compiler.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ops/ExampleCustomOp_compiler.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ops/ExampleCustomOp_inference.c#L1`](../../../../OSS/executorch/examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ops/ExampleCustomOp_inference.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |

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

**Coverage ledger:** 20 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
