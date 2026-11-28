# Aria model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/aria.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/aria.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Aria` (L25), `pip install torchao` (L104), `AriaImageProcessor` (L145), `AriaImageProcessorPil` (L150), `AriaProcessor` (L155), `AriaTextConfig` (L160). |
| [`src/transformers/models/aria/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/aria/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/aria/configuration_aria.py`#L31](../../../../OSS/transformers/src/transformers/models/aria/configuration_aria.py#L31) | moe_num_experts (`int`, *optional*, defaults to 8):
    The number of experts in the MoE layer.
moe_topk (`int`, *optional*, defaults to 2):
    The number of top experts to route to for each token.
moe_num_shared_expert; key declarations: AriaTextConfig, AriaConfig **Declarations:** `AriaTextConfig` (L31), `AriaConfig` (L108). |
| [`src/transformers/models/aria/convert_aria_weights_to_hf.py`#L57](../../../../OSS/transformers/src/transformers/models/aria/convert_aria_weights_to_hf.py#L57) | Python implementation/support module; key declarations: load_original_state_dict, convert_state_dict_to_hf, convert_aria_llama_to_hf, main **Declarations:** `load_original_state_dict` (L57), `convert_state_dict_to_hf` (L70), `convert_aria_llama_to_hf` (L86), `main` (L129). |
| [`src/transformers/models/aria/image_processing_aria.py`#L33](../../../../OSS/transformers/src/transformers/models/aria/image_processing_aria.py#L33) | max_image_size (`int`, *optional*, defaults to `self.max_image_size`):
    Maximum image size. Must be either 490 or 980.
min_image_size (`int`, *optional*, defaults to `self.min_image_size`):
    Minimum image size. Ima; key declarations: AriaImageProcessorKwargs, AriaImageProcessor **Declarations:** `AriaImageProcessorKwargs` (L33), `AriaImageProcessor` (L52). |
| [`src/transformers/models/aria/image_processing_pil_aria.py`#L34](../../../../OSS/transformers/src/transformers/models/aria/image_processing_pil_aria.py#L34) | Image processor class for Aria.; key declarations: AriaImageProcessorKwargs, AriaImageProcessorPil **Declarations:** `AriaImageProcessorKwargs` (L34), `AriaImageProcessorPil` (L53). |
| [`src/transformers/models/aria/modeling_aria.py`#L56](../../../../OSS/transformers/src/transformers/models/aria/modeling_aria.py#L56) | Feed-Forward Network module for the Aria Projector.

Args:
    in_features (`int`):
        Input embedding dimension.
    hidden_features (`int`):
        Hidden dimension of the feed-forward network.
    output_dim (`i; key declarations: AriaTextRMSNorm, AriaProjectorMLP, AriaCrossAttention, AriaProjector, AriaSharedExpertsMLP, AriaTextTopKRouter, AriaExperts, AriaTextMoELayer **Declarations:** `AriaTextRMSNorm` (L56), `AriaProjectorMLP` (L76), `AriaCrossAttention` (L101), `AriaProjector` (L156), `AriaSharedExpertsMLP` (L227), `AriaTextTopKRouter` (L253), `AriaExperts` (L275), `AriaTextMoELayer` (L319), `rotate_half` (L337), `apply_rotary_pos_emb` (L345), `repeat_kv` (L370), `eager_attention_forward` (L382) … 11 more top-level declarations. |
| [`src/transformers/models/aria/modular_aria.py`#L75](../../../../OSS/transformers/src/transformers/models/aria/modular_aria.py#L75) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `AriaTextConfig` (L75), `AriaConfig` (L111), `AriaTextRMSNorm` (L145), `AriaProjectorMLP` (L149), `AriaCrossAttention` (L174), `AriaProjector` (L229), `AriaImageProcessorKwargs` (L300), `AriaImageProcessor` (L319), `DeprecatedAriaImagesKwargs` (L501), `DeprecatedAriaProcessorKwargs` (L522), `AriaProcessor` (L527), `AriaSharedExpertsMLP` (L592) … 12 more top-level declarations. |
| [`src/transformers/models/aria/processing_aria.py`#L26](../../../../OSS/transformers/src/transformers/models/aria/processing_aria.py#L26) | split_image (`bool`, *optional*, defaults to `False`):
    Whether to split large images into multiple crops. When enabled, images exceeding the maximum size are
    divided into overlapping crops that are processed sepa; key declarations: DeprecatedAriaImagesKwargs, DeprecatedAriaProcessorKwargs, AriaProcessor **Declarations:** `DeprecatedAriaImagesKwargs` (L26), `DeprecatedAriaProcessorKwargs` (L47), `AriaProcessor` (L52). |
| [`tests/models/aria/__init__.py`](../../../../OSS/transformers/tests/models/aria/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/aria/test_image_processing_aria.py`#L33](../../../../OSS/transformers/tests/models/aria/test_image_processing_aria.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AriaImageProcessingTester` (L33), `AriaImageProcessingTest` (L89). |
| [`tests/models/aria/test_modeling_aria.py`#L52](../../../../OSS/transformers/tests/models/aria/test_modeling_aria.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AriaVisionText2TextModelTester` (L52), `AriaForConditionalGenerationModelTest` (L81), `AriaForConditionalGenerationIntegrationTest` (L118). |
| [`tests/models/aria/test_processing_aria.py`#L28](../../../../OSS/transformers/tests/models/aria/test_processing_aria.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AriaProcessorTest` (L28). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
