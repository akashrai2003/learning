# Examples / Models / Phonon

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 15

## Component responsibility

This study unit covers `examples/models/phonon` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/phonon/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/phonon/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/phonon/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/phonon/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/phonon/NOTICE#L1`](../../../../OSS/executorch/examples/models/phonon/NOTICE#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/phonon/README.md#L1`](../../../../OSS/executorch/examples/models/phonon/README.md#L1) | # ExecuTorch from this checkout; it also builds CUDA if nvcc is on PATH, |
| [`examples/models/phonon/__init__.py#L1`](../../../../OSS/executorch/examples/models/phonon/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/phonon/export_phonon.py#L69`](../../../../OSS/executorch/examples/models/phonon/export_phonon.py#L69) | Export Gradium's Phonon text-to-speech model to one ExecuTorch program. **Symbols:** `mimi_state_in_program` (L69), `attention_for` (L76), `source_transforms_for` (L83), `quantize_scheme` (L100), `quantize_asymmetric_int4` (L135), `partitioners_for` (L152), `resolve_checkpoint` (L206), `delegation_summary` (L218). |
| [`examples/models/phonon/main.cpp#L69`](../../../../OSS/executorch/examples/models/phonon/main.cpp#L69) | C/C++/CUDA implementation or interface: Timing. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Timing` (L69). |
| [`examples/models/phonon/model.py#L48`](../../../../OSS/executorch/examples/models/phonon/model.py#L48) | PyTorch definition of Gradium's Phonon text-to-speech model. **Symbols:** `PhononConfig` (L48), `head_dim` (L88), `mimi_head_dim` (L92), `hop_length` (L96), `upsample_stride` (L100), `frame_samples` (L107), `from_dict` (L111), `from_json` (L167). |
| [`examples/models/phonon/run_phonon.py#L32`](../../../../OSS/executorch/examples/models/phonon/run_phonon.py#L32) | Synthesize speech with an exported Phonon program (ExecuTorch pybindings). **Symbols:** `prepare_text` (L32), `split_sentences` (L53), `frame_budget` (L81), `NoiseGenerator` (L85), `__init__` (L91), `_uniform` (L94), `normal` (L102), `ExecuTorchPrograms` (L114). |
| [`examples/models/phonon/runner.cpp#L1`](../../../../OSS/executorch/examples/models/phonon/runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/phonon/runner.h#L38`](../../../../OSS/executorch/examples/models/phonon/runner.h#L38) | C/C++/CUDA implementation or interface: NoiseGenerator, NoiseGenerator, Voice, Chunk, Synthesis, Runner. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `NoiseGenerator` (L38), `NoiseGenerator` (L38), `Voice` (L49), `Chunk` (L54), `Synthesis` (L60), `Runner` (L68), `Runner` (L68), `FlowOutput` (L96). |
| [`examples/models/phonon/source_transformations.py#L56`](../../../../OSS/executorch/examples/models/phonon/source_transformations.py#L56) | Function-preserving module swaps for backends that lack an op or run it **Symbols:** `LayerNormFromRMSNorm` (L56), `__init__` (L61), `forward` (L67), `ELUFromExp` (L73), `forward` (L76), `SiLUFromSigmoid` (L80), `forward` (L81), `ConvTranspose1dAs2d` (L85). |
| [`examples/models/phonon/tests/__init__.py#L1`](../../../../OSS/executorch/examples/models/phonon/tests/__init__.py#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`examples/models/phonon/tests/reference.py#L20`](../../../../OSS/executorch/examples/models/phonon/tests/reference.py#L20) | Test/support file: rope_interleaved, FlowLMReference, __init__, backbone, prompt. Read the fixture, assertion and implementation contract together. **Symbols:** `rope_interleaved` (L20), `FlowLMReference` (L29), `__init__` (L30), `backbone` (L41), `prompt` (L64), `step` (L68), `_conv_stream` (L78), `_convtr_stream` (L86). |
| [`examples/models/phonon/tests/test_phonon.py#L82`](../../../../OSS/executorch/examples/models/phonon/tests/test_phonon.py#L82) | Test/support file: random_model, official_config, max_diff, TestConfig, test_official_config_matches_defaults. Read the fixture, assertion and implementation contract together. **Symbols:** `random_model` (L82), `official_config` (L91), `max_diff` (L153), `TestConfig` (L157), `test_official_config_matches_defaults` (L158), `test_rejects_unsupported_variant` (L164), `TestPrograms` (L171), `setUp` (L172). |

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

**Coverage ledger:** 15 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
