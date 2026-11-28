# Muse Spark model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/muse_spark.md`#L28](../../../../OSS/transformers/docs/source/en/model_doc/muse_spark.md#L28) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Muse Spark Open` (L28), `Overview` (L30), `Resources` (L41), `to=self<\|message\|>Explain in one sentence why the sky is usually blue.` (L81), `...` (L82), `<\|eom\|><\|start\|>assistant to=user<\|message\|>The sky is usually blue because molecules in Earth's atmosphere scatter shorter-wavelength blue sunlight in all directions much more strongly than longer-wavelength red light.<\|eot\|>` (L83). |
| [`src/transformers/models/muse_spark/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/muse_spark/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/muse_spark/configuration_muse_spark.py`#L31](../../../../OSS/transformers/src/transformers/models/muse_spark/configuration_muse_spark.py#L31) | pos_emb_height (`int`, *optional*):
    Initial position embedding height.
pos_emb_width (`int`, *optional*):
    Initial position embedding width.
patch_temporal (`int`, *optional*):
    The temporal patch size used to ; key declarations: MuseSparkVisionConfig, MuseSparkTextConfig, MuseSparkAudioConfig, MuseSparkConfig **Declarations:** `MuseSparkVisionConfig` (L31), `MuseSparkTextConfig` (L75), `MuseSparkAudioConfig` (L191), `MuseSparkConfig` (L250). |
| [`src/transformers/models/muse_spark/convert_muse_spark_weights_to_hf.py`#L380](../../../../OSS/transformers/src/transformers/models/muse_spark/convert_muse_spark_weights_to_hf.py#L380) | Convert a MuseSpark checkpoint to a Hugging Face transformers checkpoint.

The conversion streams one source shard at a time. `--resume` picks an interrupted run back up
from the last shard it finished.; key declarations: _get, _replace, resolve_snapshot, build_audio_config, build_config, permute_for_rope, transpose_router, build_weight_conversions **Declarations:** `_get` (L380), `_replace` (L390), `resolve_snapshot` (L402), `build_audio_config` (L420), `build_config` (L463), `permute_for_rope` (L692), `transpose_router` (L703), `build_weight_conversions` (L707), `resolve_audio_key` (L734), `resolve_source_key` (L752), `plan_weight_conversion` (L784), `read_safetensors_header` (L812) … 6 more top-level declarations. |
| [`src/transformers/models/muse_spark/feature_extraction_muse_spark.py`#L28](../../../../OSS/transformers/src/transformers/models/muse_spark/feature_extraction_muse_spark.py#L28) | Feature extractor class for Muse Spark Open.; key declarations: MuseSparkFeatureExtractor **Declarations:** `MuseSparkFeatureExtractor` (L28). |
| [`src/transformers/models/muse_spark/modeling_muse_spark.py`#L64](../../../../OSS/transformers/src/transformers/models/muse_spark/modeling_muse_spark.py#L64) | Collection of expert weights stored as 3D tensors.; key declarations: MuseSparkModelOutputWithPast, MuseSparkCausalLMOutputWithPast, MuseSparkRMSNorm, MuseSparkTextCenteredRMSNorm, MuseSparkTextInputScaledRMSNorm, MuseSparkTextMLP, MuseSparkTopkRouter, MuseSparkExperts **Declarations:** `MuseSparkModelOutputWithPast` (L64), `MuseSparkCausalLMOutputWithPast` (L76), `MuseSparkRMSNorm` (L86), `MuseSparkTextCenteredRMSNorm` (L107), `MuseSparkTextInputScaledRMSNorm` (L127), `MuseSparkTextMLP` (L146), `MuseSparkTopkRouter` (L162), `MuseSparkExperts` (L191), `MuseSparkMoE` (L233), `rotate_half` (L254), `apply_rotary_pos_emb` (L262), `repeat_kv` (L287) … 12 more top-level declarations. |
| [`src/transformers/models/muse_spark/modular_muse_spark.py`#L71](../../../../OSS/transformers/src/transformers/models/muse_spark/modular_muse_spark.py#L71) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MuseSparkVisionConfig` (L71), `MuseSparkTextConfig` (L79), `MuseSparkAudioConfig` (L152), `MuseSparkConfig` (L211), `MuseSparkProcessor` (L231), `MuseSparkModelOutputWithPast` (L278), `MuseSparkCausalLMOutputWithPast` (L282), `MuseSparkRMSNorm` (L286), `MuseSparkTextCenteredRMSNorm` (L290), `MuseSparkTextInputScaledRMSNorm` (L299), `MuseSparkTextMLP` (L307), `MuseSparkTopkRouter` (L313) … 12 more top-level declarations. |
| [`src/transformers/models/muse_spark/processing_muse_spark.py`#L28](../../../../OSS/transformers/src/transformers/models/muse_spark/processing_muse_spark.py#L28) | Python implementation/support module; key declarations: MuseSparkProcessor **Declarations:** `MuseSparkProcessor` (L28). |
| [`tests/models/muse_spark/__init__.py`](../../../../OSS/transformers/tests/models/muse_spark/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/muse_spark/test_feature_extraction_muse_spark.py`#L26](../../../../OSS/transformers/tests/models/muse_spark/test_feature_extraction_muse_spark.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseSparkFeatureExtractionTester` (L26), `MuseSparkFeatureExtractionTest` (L75). |
| [`tests/models/muse_spark/test_modeling_muse_spark.py`#L53](../../../../OSS/transformers/tests/models/muse_spark/test_modeling_muse_spark.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseSparkVision2TextModelTester` (L53), `MuseSparkVision2TextModelTest` (L111), `MuseSparkSmallModelIntegrationTest` (L135), `MuseSparkIntegrationTest` (L394). |
| [`tests/models/muse_spark/test_processing_muse_spark.py`#L32](../../../../OSS/transformers/tests/models/muse_spark/test_processing_muse_spark.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseSparkProcessorTest` (L32), `MuseSparkProcessingIntegrationTest` (L89). |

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
