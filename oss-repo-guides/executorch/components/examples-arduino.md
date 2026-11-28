# Examples / Arduino

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 30

## Component responsibility

This study unit covers `examples/arduino` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/arduino/.gitignore#L1`](../../../../OSS/executorch/examples/arduino/.gitignore#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/arduino/ETModel.h#L42`](../../../../OSS/executorch/examples/arduino/ETModel.h#L42) | C/C++/CUDA implementation or interface: ETModel, ETModel. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ETModel` (L42), `ETModel` (L42). |
| [`examples/arduino/ExecuTorch.h#L1`](../../../../OSS/executorch/examples/arduino/ExecuTorch.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/README.md#L115`](../../../../OSS/executorch/examples/arduino/README.md#L115) | cp -r arduino_lib/ExecuTorch ~/Documents/Arduino/libraries/ **Symbols:** `Add` (L115), `forward` (L116). |
| [`examples/arduino/RELEASING.md#L1`](../../../../OSS/executorch/examples/arduino/RELEASING.md#L1) | git fetch origin <branch-tag-or-sha> |
| [`examples/arduino/arduino_pal.cpp#L1`](../../../../OSS/executorch/examples/arduino/arduino_pal.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/build_arduino_library.sh#L1`](../../../../OSS/executorch/examples/arduino/build_arduino_library.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/arduino/examples/AddModel/AddModel.ino#L1`](../../../../OSS/executorch/examples/arduino/examples/AddModel/AddModel.ino#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/arduino/examples/AddModel/model.pte`](../../../../OSS/executorch/examples/arduino/examples/AddModel/model.pte) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`examples/arduino/examples/HelloExecuTorch/HelloExecuTorch.ino#L1`](../../../../OSS/executorch/examples/arduino/examples/HelloExecuTorch/HelloExecuTorch.ino#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/arduino/examples/HelloExecuTorch/model.pte`](../../../../OSS/executorch/examples/arduino/examples/HelloExecuTorch/model.pte) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`examples/arduino/examples/KeywordSpotting/KeywordSpotting.ino#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/KeywordSpotting.ino#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_down.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_down.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_go.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_go.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_left.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_left.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_no.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_no.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_off.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_off.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_on.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_on.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_right.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_right.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_stop.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_stop.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_up.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_up.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/mfcc_yes.h#L1`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/mfcc_yes.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/examples/KeywordSpotting/model.pte`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/model.pte) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`examples/arduino/examples/KeywordSpotting/model.pth`](../../../../OSS/executorch/examples/arduino/examples/KeywordSpotting/model.pth) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`examples/arduino/export_model.py#L44`](../../../../OSS/executorch/examples/arduino/export_model.py#L44) | Export DS-CNN keyword spotting model to model.h for Arduino. **Symbols:** `wav_to_mfcc` (L44), `train_model` (L89), `export_model` (L133), `main` (L171). |
| [`examples/arduino/generate_test_input.py#L27`](../../../../OSS/executorch/examples/arduino/generate_test_input.py#L27) | Generate MFCC test input header from a .wav audio file. **Symbols:** `wav_to_mfcc` (L27), `main` (L90). |
| [`examples/arduino/library.properties.in#L1`](../../../../OSS/executorch/examples/arduino/library.properties.in#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/arduino/platform_stubs.c#L1`](../../../../OSS/executorch/examples/arduino/platform_stubs.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/arduino/pte_to_header.py#L37`](../../../../OSS/executorch/examples/arduino/pte_to_header.py#L37) | Convert a .pte into a C header an Arduino sketch can include. **Symbols:** `c_identifier` (L37), `to_header` (L47), `main` (L66). |
| [`examples/arduino/verify_models.py#L34`](../../../../OSS/executorch/examples/arduino/verify_models.py#L34) | Check the example models against the library that will run them. **Symbols:** `library_expectations` (L34), `model_calls` (L59), `main` (L76). |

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

**Coverage ledger:** 30 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
