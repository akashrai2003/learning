# Examples / Qualcomm / Qaihub Scripts

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 21

## Component responsibility

This study unit covers `examples/qualcomm/qaihub_scripts` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/qualcomm/qaihub_scripts/llama/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/qaihub_scripts/llama/README.md#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/README.md#L1) | This file provides you the instructions to run LLAMA2 and LLAMA3 with different parameters via Qualcomm HTP backend. Following settings support for Llama-2-7b-chat-hf and Llama-3-8b-chat-hf |
| [`examples/qualcomm/qaihub_scripts/llama/llama2/qaihub_llama2_7b.py#L33`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/llama2/qaihub_llama2_7b.py#L33) | Python module: main, compute_pos_embedding, post_process. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L33), `compute_pos_embedding` (L141), `post_process` (L152). |
| [`examples/qualcomm/qaihub_scripts/llama/llama2/qaihub_llama2_7b_runner.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/llama2/qaihub_llama2_7b_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/qaihub_scripts/llama/llama3/qaihub_llama3_8b.py#L32`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/llama3/qaihub_llama3_8b.py#L32) | Python module: main, compute_pos_embedding, post_process. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L32), `compute_pos_embedding` (L142), `post_process` (L153). |
| [`examples/qualcomm/qaihub_scripts/llama/llama3/qaihub_llama3_8b_runner.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/llama3/qaihub_llama3_8b_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/qaihub_scripts/llama/runner/io_memory.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/runner/io_memory.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/qaihub_scripts/llama/runner/io_memory.h#L31`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/runner/io_memory.h#L31) | C/C++/CUDA implementation or interface: Memory, Memory, BertMemory, BertMemory, IO, ThreadPool. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Memory` (L31), `Memory` (L31), `BertMemory` (L58), `BertMemory` (L58), `IO` (L71), `ThreadPool` (L95), `ThreadPool` (L95), `JobInfo` (L104). |
| [`examples/qualcomm/qaihub_scripts/llama/runner/runner.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/runner/runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/qaihub_scripts/llama/runner/runner.h#L27`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/llama/runner/runner.h#L27) | C/C++/CUDA implementation or interface: Runner, Runner, Stats. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Runner` (L27), `Runner` (L27), `Stats` (L39). |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/README.md#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/README.md#L1) | This file provides you the instructions to run Stable-Diffusion-v2.1 with different parameters via Qualcomm HTP backend. We will demonstrate how to run Stable Diffusion v2.1 on mobile devices using context binaries from  |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/install_requirements.sh#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/install_requirements.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/qaihub_stable_diffusion.py#L45`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/qaihub_stable_diffusion.py#L45) | Python module: get_quant_data, get_encodings, get_time_embedding, build_args_parser, broadcast_ut_result, save_result. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_quant_data` (L45), `get_encodings` (L58), `get_time_embedding` (L98), `build_args_parser` (L106), `broadcast_ut_result` (L185), `save_result` (L202), `inference` (L209), `post_process_vae` (L328). |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/qaihub_stable_diffusion_runner.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/qaihub_stable_diffusion_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/runner/runner.cpp#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/runner/runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/runner/runner.h#L22`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/runner/runner.h#L22) | C/C++/CUDA implementation or interface: Runner, Runner, Stats. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Runner` (L22), `Runner` (L22), `Stats` (L43). |
| [`examples/qualcomm/qaihub_scripts/stable_diffusion/stable_diffusion_lib.py#L5`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/stable_diffusion/stable_diffusion_lib.py#L5) | Python module: StableDiffusion, __init__, __call__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `StableDiffusion` (L5), `__init__` (L6), `__call__` (L18). |
| [`examples/qualcomm/qaihub_scripts/utils/README.md#L1`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/utils/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/qualcomm/qaihub_scripts/utils/export.py#L33`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/utils/export.py#L33) | Python module: get_logger, get_io_info, fill_tensor_info, get_ones_tensor, get_tensor_with_encoding, get_tensor. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_logger` (L33), `get_io_info` (L48), `fill_tensor_info` (L49), `get_ones_tensor` (L88), `get_tensor_with_encoding` (L96), `get_tensor` (L113), `to_context_binary` (L151), `compile` (L223). |
| [`examples/qualcomm/qaihub_scripts/utils/utils.py#L17`](../../../../OSS/executorch/examples/qualcomm/qaihub_scripts/utils/utils.py#L17) | Python module: preprocess_binary, get_encoding, gen_pte_from_ctx_bin. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `preprocess_binary` (L17), `get_encoding` (L24), `gen_pte_from_ctx_bin` (L61). |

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

**Coverage ledger:** 21 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
