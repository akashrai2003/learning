# Extension / Image

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 23

## Component responsibility

This study unit covers `extension/image` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/image/BUCK#L1`](../../../../OSS/executorch/extension/image/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/image/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/image/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/image/benchmark/BUCK#L1`](../../../../OSS/executorch/extension/image/benchmark/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/image/benchmark/README.md#L1`](../../../../OSS/executorch/extension/image/benchmark/README.md#L1) | buck2 run -c cxx.extra_cxxflags=-Os $TARGET -- --out=/tmp/new.txt |
| [`extension/image/benchmark/compare_benchmarks.py#L34`](../../../../OSS/executorch/extension/image/benchmark/compare_benchmarks.py#L34) | Compare two image_processor_benchmark result files. **Symbols:** `path_bucket` (L34), `parse` (L45), `main` (L70), `summary` (L106). |
| [`extension/image/benchmark/image_processor_benchmark.cpp#L125`](../../../../OSS/executorch/extension/image/benchmark/image_processor_benchmark.cpp#L125) | C/C++/CUDA implementation or interface: Stats, Variant, YuvInput, YuvVariant, Size. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Stats` (L125), `Variant` (L227), `YuvInput` (L240), `YuvVariant` (L322), `Size` (L331). |
| [`extension/image/benchmark/targets.bzl#L3`](../../../../OSS/executorch/extension/image/benchmark/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/image/image_processor.cpp#L262`](../../../../OSS/executorch/extension/image/image_processor.cpp#L262) | C/C++/CUDA implementation or interface: ImageProcessor, ImageProcessor. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ImageProcessor` (L262), `ImageProcessor` (L262). |
| [`extension/image/image_processor.h#L25`](../../../../OSS/executorch/extension/image/image_processor.h#L25) | C/C++/CUDA implementation or interface: ImageProcessor, ImageProcessor, Impl, Impl. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ImageProcessor` (L25), `ImageProcessor` (L25), `Impl` (L137), `Impl` (L137). |
| [`extension/image/image_processor_apple.cpp#L111`](../../../../OSS/executorch/extension/image/image_processor_apple.cpp#L111) | C/C++/CUDA implementation or interface: ScratchBuffer, ScratchBuffer, ImageProcessor, ImageProcessor, GpuResizeDims, BgraView. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ScratchBuffer` (L111), `ScratchBuffer` (L111), `ImageProcessor` (L141), `ImageProcessor` (L141), `GpuResizeDims` (L262), `BgraView` (L318). |
| [`extension/image/image_processor_apple.h#L1`](../../../../OSS/executorch/extension/image/image_processor_apple.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/image/image_processor_apple_gpu.h#L1`](../../../../OSS/executorch/extension/image/image_processor_apple_gpu.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/image/image_processor_apple_gpu.mm#L1`](../../../../OSS/executorch/extension/image/image_processor_apple_gpu.mm#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/image/image_processor_common.cpp#L1`](../../../../OSS/executorch/extension/image/image_processor_common.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/image/image_processor_config.h#L20`](../../../../OSS/executorch/extension/image/image_processor_config.h#L20) | C/C++/CUDA implementation or interface: NormalizedRect, ColorFormat, YUVFormat, YUVRange, ResizeMode, LetterboxAnchor. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `NormalizedRect` (L20), `ColorFormat` (L29), `YUVFormat` (L34), `YUVRange` (L44), `ResizeMode` (L49), `LetterboxAnchor` (L54), `Orientation` (L62), `Normalization` (L69). |
| [`extension/image/image_processor_simd.cpp#L1`](../../../../OSS/executorch/extension/image/image_processor_simd.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/image/image_processor_simd.h#L1`](../../../../OSS/executorch/extension/image/image_processor_simd.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/image/targets.bzl#L20`](../../../../OSS/executorch/extension/image/targets.bzl#L20) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L20). |
| [`extension/image/test/BUCK#L1`](../../../../OSS/executorch/extension/image/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/image/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/image/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/image/test/image_processor_apple_test.cpp#L35`](../../../../OSS/executorch/extension/image/test/image_processor_apple_test.cpp#L35) | Test/support file: AppleImageProcessorTestEnvironment, AppleImageProcessorTestEnvironment, PlanarYuv. Read the fixture, assertion and implementation contract together. **Symbols:** `AppleImageProcessorTestEnvironment` (L35), `AppleImageProcessorTestEnvironment` (L35), `PlanarYuv` (L273). |
| [`extension/image/test/image_processor_test.cpp#L26`](../../../../OSS/executorch/extension/image/test/image_processor_test.cpp#L26) | Test/support file: ImageProcessorTestEnvironment, ImageProcessorTestEnvironment, Rgb, YuvImage, ProcessTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ImageProcessorTestEnvironment` (L26), `ImageProcessorTestEnvironment` (L26), `Rgb` (L58), `YuvImage` (L164), `ProcessTest` (L263), `ProcessTest` (L263), `ProcessErrorCase` (L1307), `ProcessErrorTest` (L1316). |
| [`extension/image/test/targets.bzl#L3`](../../../../OSS/executorch/extension/image/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |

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

**Coverage ledger:** 23 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
