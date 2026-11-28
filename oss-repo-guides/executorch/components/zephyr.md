# Zephyr

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 32

## Component responsibility

This study unit covers `zephyr` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`zephyr/CMakeLists.txt#L1`](../../../../OSS/executorch/zephyr/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/Kconfig#L1`](../../../../OSS/executorch/zephyr/Kconfig#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/README.md#L1`](../../../../OSS/executorch/zephyr/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`zephyr/executorch.yaml#L1`](../../../../OSS/executorch/zephyr/executorch.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`zephyr/module.yml#L1`](../../../../OSS/executorch/zephyr/module.yml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`zephyr/samples/hello-executorch/CMakeLists.txt#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/Kconfig#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/Kconfig#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/README.md#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`zephyr/samples/hello-executorch/boards/arduino_uno_q.conf#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/boards/arduino_uno_q.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/boards/mps3_corstone300_fvp.conf#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/boards/mps3_corstone300_fvp.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/boards/mps3_corstone300_fvp.overlay#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/boards/mps3_corstone300_fvp.overlay#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/boards/mps4_corstone320_fvp.conf#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/boards/mps4_corstone320_fvp.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/models/add.py#L21`](../../../../OSS/executorch/zephyr/samples/hello-executorch/models/add.py#L21) | Python module: myModelAdd, __init__, forward. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `myModelAdd` (L21), `__init__` (L22), `forward` (L25). |
| [`zephyr/samples/hello-executorch/prj.conf#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/prj.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/hello-executorch/src/arm_executor_runner.cpp#L1`](../../../../OSS/executorch/zephyr/samples/hello-executorch/src/arm_executor_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`zephyr/samples/mv2-ethosu/CMakeLists.txt#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/Kconfig#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/Kconfig#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/README.md#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_he.conf#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_he.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_he.overlay#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_he.overlay#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_hp.conf#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_hp.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_hp.overlay#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/ensemble_e8_dk_ae822fa0e5597ls0_rtss_hp.overlay#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/mps3_corstone300_fvp.conf#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/mps3_corstone300_fvp.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/mps3_corstone300_fvp.overlay#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/mps3_corstone300_fvp.overlay#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/mps4_corstone320_fvp.conf#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/mps4_corstone320_fvp.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/boards/mps4_corstone320_fvp.overlay#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/boards/mps4_corstone320_fvp.overlay#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/gen_input.py#L36`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/gen_input.py#L36) | Generate src/mv2_input.h from a real image. **Symbols:** `main` (L36). |
| [`zephyr/samples/mv2-ethosu/model_section.ld.in#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/model_section.ld.in#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/prj.conf#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/prj.conf#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`zephyr/samples/mv2-ethosu/sample.yaml#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/sample.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`zephyr/samples/mv2-ethosu/src/main.cpp#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/src/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`zephyr/samples/mv2-ethosu/src/mv2_input.h#L1`](../../../../OSS/executorch/zephyr/samples/mv2-ethosu/src/mv2_input.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |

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

**Coverage ledger:** 32 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
