# Extension / Diffusers

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 13

## Component responsibility

This study unit covers `extension/diffusers` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/diffusers/README.md#L1`](../../../../OSS/executorch/extension/diffusers/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`extension/diffusers/__init__.py#L1`](../../../../OSS/executorch/extension/diffusers/__init__.py#L1) | Experimental Python APIs for running Hugging Face Diffusers models. |
| [`extension/diffusers/metadata.py#L42`](../../../../OSS/executorch/extension/diffusers/metadata.py#L42) | Constant-method metadata for experimental Diffusers programs. **Symbols:** `DiffusionMetadata` (L42), `to_constant_methods` (L68), `from_constant_method_values` (L103). |
| [`extension/diffusers/pipeline_behaviors/__init__.py#L1`](../../../../OSS/executorch/extension/diffusers/pipeline_behaviors/__init__.py#L1) | Supported diffusion pipeline specifications and registry. |
| [`extension/diffusers/pipeline_behaviors/_stable_diffusion.py#L16`](../../../../OSS/executorch/extension/diffusers/pipeline_behaviors/_stable_diffusion.py#L16) | Shared runtime behavior for Stable Diffusion pipelines. **Symbols:** `StableDiffusionPipelineBehavior` (L16), `create_latents` (L19), `prepare_encoded_latents` (L45), `prepare_img2img_latents` (L59). |
| [`extension/diffusers/pipeline_behaviors/base.py#L17`](../../../../OSS/executorch/extension/diffusers/pipeline_behaviors/base.py#L17) | Contracts and data types for diffusion pipeline specifications. **Symbols:** `DiffusionPipelineBehavior` (L17), `assemble_conditioning` (L33), `should_use_cfg` (L39), `create_latents` (L44), `prepare_encoded_latents` (L59), `prepare_img2img_latents` (L72), `prepare_schedule` (L86), `prepare_model_input` (L99). |
| [`extension/diffusers/pipeline_behaviors/flux.py#L17`](../../../../OSS/executorch/extension/diffusers/pipeline_behaviors/flux.py#L17) | FLUX text-to-image runtime behavior. **Symbols:** `pack_latents` (L17), `unpack_latents` (L29), `image_position_ids` (L47), `FluxPipelineBehavior` (L55), `assemble_conditioning` (L70), `should_use_cfg` (L74), `create_latents` (L77), `prepare_encoded_latents` (L96). |
| [`extension/diffusers/pipeline_behaviors/sd15.py#L16`](../../../../OSS/executorch/extension/diffusers/pipeline_behaviors/sd15.py#L16) | Stable Diffusion 1.5 runtime pipeline specification. **Symbols:** `SD15PipelineBehavior` (L16), `assemble_conditioning` (L31), `prepare_denoiser_inputs` (L36). |
| [`extension/diffusers/pipeline_behaviors/sdxl.py#L16`](../../../../OSS/executorch/extension/diffusers/pipeline_behaviors/sdxl.py#L16) | Stable Diffusion XL runtime pipeline specification. **Symbols:** `SDXLPipelineBehavior` (L16), `assemble_conditioning` (L31), `prepare_denoiser_inputs` (L37). |
| [`extension/diffusers/requirements.txt#L1`](../../../../OSS/executorch/extension/diffusers/requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/diffusers/runner.py#L27`](../../../../OSS/executorch/extension/diffusers/runner.py#L27) | Host-side runner for experimental multi-method Diffusers programs. **Symbols:** `_execute` (L27), `_cast_floating_tensors` (L41), `_preprocess_image` (L49), `DiffusionRunner` (L66), `__init__` (L69), `from_huggingface` (L85), `_method` (L116), `_read_program_metadata` (L124). |
| [`extension/diffusers/test/__init__.py#L1`](../../../../OSS/executorch/extension/diffusers/test/__init__.py#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/diffusers/test/test_diffusers.py#L40`](../../../../OSS/executorch/extension/diffusers/test/test_diffusers.py#L40) | Test/support file: _config, _model_info, ConfigValidationTest, test_model_dimensions_must_be_positive, test_max_sequence_lengths_must_be_positive. Read the fixture, assertion and implementation contract together. **Symbols:** `_config` (L40), `_model_info` (L69), `ConfigValidationTest` (L82), `test_model_dimensions_must_be_positive` (L83), `test_max_sequence_lengths_must_be_positive` (L87), `test_component_dtypes_must_be_supported` (L95), `test_dynamic_example_size_must_be_within_bounds` (L104), `test_dynamic_bounds_must_be_ordered` (L119). |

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

**Coverage ledger:** 13 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
