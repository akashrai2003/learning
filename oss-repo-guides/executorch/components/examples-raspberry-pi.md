# Examples / Raspberry Pi

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `examples/raspberry_pi` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/raspberry_pi/glibc_compat.c#L1`](../../../../OSS/executorch/examples/raspberry_pi/glibc_compat.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/raspberry_pi/pico2/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/raspberry_pi/pico2/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/raspberry_pi/pico2/README.md#L1`](../../../../OSS/executorch/examples/raspberry_pi/pico2/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/raspberry_pi/pico2/build_firmware_pico.sh#L1`](../../../../OSS/executorch/examples/raspberry_pi/pico2/build_firmware_pico.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/raspberry_pi/pico2/export_mlp_mnist.py#L25`](../../../../OSS/executorch/examples/raspberry_pi/pico2/export_mlp_mnist.py#L25) | A small MLP for MNIST digit classification. **Symbols:** `TinyMLPMNIST` (L25), `__init__` (L28), `forward` (L34), `create_balanced_model` (L43), `test_comprehensive` (L122), `create_digit_1` (L131), `create_digit_7` (L142), `create_digit_0` (L155). |
| [`examples/raspberry_pi/pico2/export_mlp_mnist_cmsis.py#L44`](../../../../OSS/executorch/examples/raspberry_pi/pico2/export_mlp_mnist_cmsis.py#L44) | Export the TinyMLP MNIST model with INT8 quantization for CMSIS-NN acceleration. **Symbols:** `get_calibration_data` (L44), `quantize_model` (L70), `export_to_pte` (L90), `main` (L113). |
| [`examples/raspberry_pi/pico2/main.cpp#L234`](../../../../OSS/executorch/examples/raspberry_pi/pico2/main.cpp#L234) | C/C++/CUDA implementation or interface: TestCase. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TestCase` (L234). |
| [`examples/raspberry_pi/pico2/model_pte.c#L1`](../../../../OSS/executorch/examples/raspberry_pi/pico2/model_pte.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/raspberry_pi/pico2/model_pte.h#L1`](../../../../OSS/executorch/examples/raspberry_pi/pico2/model_pte.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/raspberry_pi/pico2/pte_to_array.py#L34`](../../../../OSS/executorch/examples/raspberry_pi/pico2/pte_to_array.py#L34) | Automated PTE to Array Injector for ExecuTorch **Symbols:** `generate_hex_array` (L34), `dump_to_text_file` (L50), `find_and_replace_array` (L59), `update_model_file` (L76), `add_custom_pattern` (L99), `list_patterns` (L105), `main` (L112). |
| [`examples/raspberry_pi/setup.sh#L1`](../../../../OSS/executorch/examples/raspberry_pi/setup.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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
