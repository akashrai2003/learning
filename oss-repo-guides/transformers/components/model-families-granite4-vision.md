# Granite4 Vision model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/granite4_vision.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/granite4_vision.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Granite4Vision` (L25), `Usage Tips` (L43), `Granite4VisionConfig` (L159), `Granite4VisionTextConfig` (L163), `Granite4VisionProcessor` (L167), `Granite4VisionModel` (L172). |
| [`src/transformers/models/granite4_vision/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/granite4_vision/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/granite4_vision/configuration_granite4_vision.py`#L33](../../../../OSS/transformers/src/transformers/models/granite4_vision/configuration_granite4_vision.py#L33) | ```python
>>> from transformers import Granite4VisionTextModel, Granite4VisionTextConfig

>>> # Initializing a Granite4VisionText granite4_vision_text-3b style configuration
>>> configuration = Granite4VisionTextConfig(); key declarations: Granite4VisionTextConfig, Granite4VisionConfig **Declarations:** `Granite4VisionTextConfig` (L33), `Granite4VisionConfig` (L100). |
| [`src/transformers/models/granite4_vision/modeling_granite4_vision.py`#L61](../../../../OSS/transformers/src/transformers/models/granite4_vision/modeling_granite4_vision.py#L61) | deepstack_features (`list[tuple[int, list[torch.Tensor]]]`, *optional*):
    List of `(llm_layer_idx, packed_features)` pairs produced by the deepstack
    and spatial projectors. Each entry targets one LLM decoder layer; key declarations: Granite4VisionModelOutputWithPast, Granite4VisionCausalLMOutputWithPast, Granite4VisionImageFeaturesOutput, interpolate_downsample, spatial_offset_downsample, Granite4VisionWindowQFormerDownsampler, Granite4VisionTextRotaryEmbedding, rotate_half **Declarations:** `Granite4VisionModelOutputWithPast` (L61), `Granite4VisionCausalLMOutputWithPast` (L82), `Granite4VisionImageFeaturesOutput` (L111), `interpolate_downsample` (L125), `spatial_offset_downsample` (L133), `Granite4VisionWindowQFormerDownsampler` (L143), `Granite4VisionTextRotaryEmbedding` (L221), `rotate_half` (L267), `apply_rotary_pos_emb` (L275), `repeat_kv` (L300), `eager_attention_forward` (L312), `Granite4VisionTextAttention` (L338) … 10 more top-level declarations. |
| [`src/transformers/models/granite4_vision/modular_granite4_vision.py`#L56](../../../../OSS/transformers/src/transformers/models/granite4_vision/modular_granite4_vision.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Granite4VisionModelOutputWithPast` (L56), `Granite4VisionCausalLMOutputWithPast` (L67), `Granite4VisionImageFeaturesOutput` (L88), `Granite4VisionTextConfig` (L102), `Granite4VisionConfig` (L107), `Granite4VisionProcessor` (L172), `interpolate_downsample` (L247), `spatial_offset_downsample` (L255), `Granite4VisionWindowQFormerDownsampler` (L265), `Granite4VisionTextRotaryEmbedding` (L346), `Granite4VisionTextAttention` (L350), `Granite4VisionTextDecoderLayer` (L354) … 4 more top-level declarations. |
| [`src/transformers/models/granite4_vision/processing_granite4_vision.py`#L30](../../../../OSS/transformers/src/transformers/models/granite4_vision/processing_granite4_vision.py#L30) | Python implementation/support module; key declarations: Granite4VisionProcessor **Declarations:** `Granite4VisionProcessor` (L30). |
| [`tests/models/granite4_vision/__init__.py`](../../../../OSS/transformers/tests/models/granite4_vision/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/granite4_vision/test_modeling_granite4_vision.py`#L44](../../../../OSS/transformers/tests/models/granite4_vision/test_modeling_granite4_vision.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Granite4VisionModelTester` (L44), `Granite4VisionModelTest` (L105), `Granite4VisionIntegrationTest` (L140). |
| [`tests/models/granite4_vision/test_processing_granite4_vision.py`#L27](../../../../OSS/transformers/tests/models/granite4_vision/test_processing_granite4_vision.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Granite4VisionProcessorTest` (L27). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
