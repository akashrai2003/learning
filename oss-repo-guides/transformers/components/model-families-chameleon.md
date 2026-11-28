# Chameleon model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/chameleon.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/chameleon.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Chameleon` (L18), `Overview` (L25), `Usage tips` (L51), `Usage example` (L62), `Single image inference` (L64), `prepare image and text prompt` (L79). |
| [`src/transformers/models/chameleon/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/chameleon/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/chameleon/configuration_chameleon.py`#L28](../../../../OSS/transformers/src/transformers/models/chameleon/configuration_chameleon.py#L28) | chameleon model configuration; key declarations: ChameleonVQVAEConfig, ChameleonConfig **Declarations:** `ChameleonVQVAEConfig` (L28), `ChameleonConfig` (L66). |
| [`src/transformers/models/chameleon/convert_chameleon_weights_to_hf.py`#L70](../../../../OSS/transformers/src/transformers/models/chameleon/convert_chameleon_weights_to_hf.py#L70) | Python implementation/support module; key declarations: compute_intermediate_size, read_json, write_json, write_model, main **Declarations:** `compute_intermediate_size` (L70), `read_json` (L74), `write_json` (L79), `write_model` (L84), `main` (L437). |
| [`src/transformers/models/chameleon/image_processing_chameleon.py`#L26](../../../../OSS/transformers/src/transformers/models/chameleon/image_processing_chameleon.py#L26) | Image processor class for Chameleon.; key declarations: ChameleonImageProcessor **Declarations:** `ChameleonImageProcessor` (L26). |
| [`src/transformers/models/chameleon/image_processing_pil_chameleon.py`#L23](../../../../OSS/transformers/src/transformers/models/chameleon/image_processing_pil_chameleon.py#L23) | Image processor class for Chameleon.; key declarations: ChameleonImageProcessorPil **Declarations:** `ChameleonImageProcessorPil` (L23). |
| [`src/transformers/models/chameleon/modeling_chameleon.py`#L52](../../../../OSS/transformers/src/transformers/models/chameleon/modeling_chameleon.py#L52) | Generated/copy-linked implementation from `transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Chameleon`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Chameleon`. **Declarations:** `ChameleonVQVAEModelOutput` (L52), `ChameleonRMSNorm` (L68), `ChameleonRotaryEmbedding` (L89), `rotate_half` (L136), `apply_rotary_pos_emb` (L144), `ChameleonMLP` (L170), `ChameleonLayerNorm` (L187), `repeat_kv` (L206), `eager_attention_forward` (L219), `ChameleonAttention` (L244), `ChameleonDecoderLayer` (L339), `ChameleonSwinDecoderLayer` (L410) … 10 more top-level declarations. |
| [`src/transformers/models/chameleon/processing_chameleon.py`#L35](../../../../OSS/transformers/src/transformers/models/chameleon/processing_chameleon.py#L35) | Processor class for Chameleon.; key declarations: DeprecatedChameleonTextKwargs, ChameleonProcessorKwargs, ChameleonProcessor **Declarations:** `DeprecatedChameleonTextKwargs` (L35), `ChameleonProcessorKwargs` (L47), `ChameleonProcessor` (L60). |
| [`tests/models/chameleon/__init__.py`](../../../../OSS/transformers/tests/models/chameleon/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/chameleon/test_image_processing_chameleon.py`#L33](../../../../OSS/transformers/tests/models/chameleon/test_image_processing_chameleon.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ChameleonImageProcessingTester` (L33), `ChameleonImageProcessingTest` (L48). |
| [`tests/models/chameleon/test_modeling_chameleon.py`#L51](../../../../OSS/transformers/tests/models/chameleon/test_modeling_chameleon.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ChameleonModelTester` (L51), `ChameleonModelTest` (L182), `ChameleonVision2SeqModelTester` (L236), `ChameleonVision2SeqModelTest` (L263), `ChameleonIntegrationTest` (L362). |
| [`tests/models/chameleon/test_processing_chameleon.py`#L27](../../../../OSS/transformers/tests/models/chameleon/test_processing_chameleon.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `ChameleonProcessorTest` (L27). |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
