# Bark model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/bark.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/bark.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Bark` (L14), `Overview` (L20), `Optimizing Bark` (L36), `Using half-precision` (L40), `Using CPU offload` (L51), `Using Flash Attention 2` (L63). |
| [`src/transformers/models/bark/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/bark/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/bark/configuration_bark.py`#L28](../../../../OSS/transformers/src/transformers/models/bark/configuration_bark.py#L28) | BARK model configuration; key declarations: BarkSubModelConfig, BarkSemanticConfig, BarkCoarseConfig, BarkFineConfig, BarkConfig **Declarations:** `BarkSubModelConfig` (L28), `BarkSemanticConfig` (L66), `BarkCoarseConfig` (L103), `BarkFineConfig` (L140), `BarkConfig` (L186). |
| [`src/transformers/models/bark/convert_suno_to_hf.py`#L80](../../../../OSS/transformers/src/transformers/models/bark/convert_suno_to_hf.py#L80) | Convert Bark checkpoint.; key declarations: _get_ckpt_path, _download, _load_model, load_model, load_whole_bark_model **Declarations:** `_get_ckpt_path` (L80), `_download` (L87), `_load_model` (L92), `load_model` (L161), `load_whole_bark_model` (L212). |
| [`src/transformers/models/bark/generation_configuration_bark.py`#L25](../../../../OSS/transformers/src/transformers/models/bark/generation_configuration_bark.py#L25) | BARK model generation configuration; key declarations: BarkSemanticGenerationConfig, BarkCoarseGenerationConfig, BarkFineGenerationConfig, BarkGenerationConfig **Declarations:** `BarkSemanticGenerationConfig` (L25), `BarkCoarseGenerationConfig` (L116), `BarkFineGenerationConfig` (L196), `BarkGenerationConfig` (L238). |
| [`src/transformers/models/bark/modeling_bark.py`#L67](../../../../OSS/transformers/src/transformers/models/bark/modeling_bark.py#L67) | Generated/copy-linked implementation from `transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads`. **Declarations:** `BarkSelfAttention` (L67), `BarkSelfFlashAttention2` (L179), `BarkMLP` (L252), `BarkBlock` (L268), `BarkPreTrainedModel` (L320), `BarkCausalModel` (L355), `BarkSemanticModel` (L520), `BarkCoarseModel` (L636), `BarkFineModel` (L860), `BarkModel` (L1254). |
| [`src/transformers/models/bark/processing_bark.py`#L35](../../../../OSS/transformers/src/transformers/models/bark/processing_bark.py#L35) | Processor class for Bark; key declarations: BarkProcessor **Declarations:** `BarkProcessor` (L35). |
| [`tests/models/bark/__init__.py`](../../../../OSS/transformers/tests/models/bark/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/bark/test_modeling_bark.py`#L63](../../../../OSS/transformers/tests/models/bark/test_modeling_bark.py#L63) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BarkSemanticModelTester` (L63), `BarkCoarseModelTester` (L194), `BarkFineModelTester` (L325), `BarkModelTester` (L460), `BarkSemanticModelTest` (L511), `BarkCoarseModelTest` (L559), `BarkFineModelTest` (L607), `BarkModelIntegrationTests` (L826). |
| [`tests/models/bark/test_processing_bark.py`#L27](../../../../OSS/transformers/tests/models/bark/test_processing_bark.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BarkProcessorTest` (L27). |

## Trace the architecture and its checkpoint contract

1. Begin with the family configuration class. Record `model_type`, defaults, derived fields, accepted config keys, and backward-compatibility behavior; compare with a real checkpoint `config.json` or processor/tokenizer metadata.
2. Follow the public Auto mapping from model type/architecture to class. Then follow the model class constructor, nested layer structure, `forward`, output dataclass, and cache/attention path. The common Auto selection path is in [`configuration_auto.py`](../../../../OSS/transformers/src/transformers/models/auto/configuration_auto.py#L288-L334) and [`auto_factory.py`](../../../../OSS/transformers/src/transformers/models/auto/auto_factory.py#L250-L330).
3. Trace checkpoint loading into parameter names and tensor transforms. Write down tied weights, shape/layout conversions, missing/unexpected keys, dtype/device placement, and whether the family uses a tokenizer, processor, image/audio/video processor, or multiple modalities.
4. Compare one test from this family with the model test harness. Identify its tiny config, fake inputs, expected output shapes, and which shared mixins add coverage. Model docs in this component describe the supported tasks, checkpoint examples and limitations.
5. If `modular_*.py` is assigned here, treat it as a generator source. The repository `AGENTS.md` says generated standalone model files may be rewritten by `make fix-repo`; inspect every generated file changed by the converter. `# Copied from` blocks similarly point to a source of truth.

### Contribution drills

- Draw the input/output tensor shapes for embedding, one transformer block, normalization and task head. State which dimensions are config-derived and which are checkpoint-derived.
- Map one checkpoint key to the destination module parameter, including any transpose/concatenation/sharding conversion. Find the test that protects this mapping.
- Change one config default on paper and list affected Auto mappings, docs, serialization, tests, generation/cache semantics and model variants before editing.
- For a modular model, modify a tiny behavior in the modular source on a scratch branch and predict every generated file that should change; never edit the clone for this learning guide.

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
