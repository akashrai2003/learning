# Examples / Openvino

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `examples/openvino` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/openvino/README.md#L1`](../../../../OSS/executorch/examples/openvino/README.md#L1) | Follow the [OpenVINO backend setup instructions](../../../../OSS/executorch/backends/openvino/README.md) for prerequisites and setup. |
| [`examples/openvino/aot_optimize_and_infer.py#L37`](../../../../OSS/executorch/examples/openvino/aot_optimize_and_infer.py#L37) | Loads a pre-trained model from the specified model suite. **Symbols:** `load_model` (L37), `load_calibration_dataset` (L63), `infer_model` (L110), `validate_model` (L156), `main` (L187), `transform_fn` (L276). |
| [`examples/openvino/llama/README.md#L1`](../../../../OSS/executorch/examples/openvino/llama/README.md#L1) | Follow the [model preparation steps](../../../../OSS/executorch/examples/models/llama/README.md#step-2-prepare-model) to download model files. The source README records which model variants this export route was verified with. |
| [`examples/openvino/llama/llama3_2_ov_4wo.yaml#L1`](../../../../OSS/executorch/examples/openvino/llama/llama3_2_ov_4wo.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/openvino/qwen2_5/README.md#L1`](../../../../OSS/executorch/examples/openvino/qwen2_5/README.md#L1) | cmake -DCMAKE_INSTALL_PREFIX=cmake-out \ |
| [`examples/openvino/qwen2_5/qwen2_5_1_5b_ov_4wo.yaml#L1`](../../../../OSS/executorch/examples/openvino/qwen2_5/qwen2_5_1_5b_ov_4wo.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/openvino/stable_diffusion/README.md#L1`](../../../../OSS/executorch/examples/openvino/stable_diffusion/README.md#L1) | Follow the [OpenVINO backend setup instructions](../../../../OSS/executorch/backends/openvino/README.md) for prerequisites and setup. |
| [`examples/openvino/stable_diffusion/export_lcm.py#L38`](../../../../OSS/executorch/examples/openvino/stable_diffusion/export_lcm.py#L38) | Export Latent Consistency Model (LCM) components to OpenVINO PTE files **Symbols:** `LCMOpenVINOExporter` (L38), `__init__` (L41), `load_models` (L56), `get_unet_calibration_dataset` (L61), `UNetWrapper` (L70), `__init__` (L71), `_pick_correct_arg_or_kwarg` (L79), `_process_inputs` (L92). |
| [`examples/openvino/stable_diffusion/openvino_lcm.py#L32`](../../../../OSS/executorch/examples/openvino/stable_diffusion/openvino_lcm.py#L32) | OpenVINO optimized Latent Consistency Model pipeline for Intel hardware **Symbols:** `OpenVINOLCMPipeline` (L32), `__init__` (L35), `load_tokenizer` (L48), `initialize_scheduler` (L60), `load_model_component` (L74), `encode_prompt` (L89), `denoise_latents` (L122), `decode_image` (L193). |
| [`examples/openvino/stable_diffusion/requirements.txt#L1`](../../../../OSS/executorch/examples/openvino/stable_diffusion/requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 10 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
