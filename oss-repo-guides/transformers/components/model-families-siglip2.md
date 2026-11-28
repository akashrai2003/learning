# Siglip2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/siglip2.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/siglip2.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SigLIP2` (L25), `Overview` (L27), `follows the pipeline prompt template to get same results` (L73), `IMPORTANT: we pass `padding=max_length` and `max_length=64` since the model was trained with this` (L76), `default value for `max_num_patches` is 256, but you can increase resulted image resolution providing higher values e.g. `max_num_patches=512`` (L106), `follows the pipeline prompt template to get same results` (L140). |
| [`src/transformers/models/siglip2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/siglip2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/siglip2/configuration_siglip2.py`#L30](../../../../OSS/transformers/src/transformers/models/siglip2/configuration_siglip2.py#L30) | Example:

```python
>>> from transformers import Siglip2TextConfig, Siglip2TextModel

>>> # Initializing a Siglip2TextConfig with google/siglip2-base-patch16-224 style configuration
>>> configuration = Siglip2TextConfig(; key declarations: Siglip2TextConfig, Siglip2VisionConfig, Siglip2Config **Declarations:** `Siglip2TextConfig` (L30), `Siglip2VisionConfig` (L73), `Siglip2Config` (L117). |
| [`src/transformers/models/siglip2/convert_siglip2_to_hf.py`#L150](../../../../OSS/transformers/src/transformers/models/siglip2/convert_siglip2_to_hf.py#L150) | Convert Siglip2 checkpoints from the original repository.

URL: https://github.com/google-research/big_vision/tree/main; key declarations: get_siglip2_config, get_siglip2_tokenizer, get_siglip2_image_processor, flatten_nested_dict, split_encoderblock_layers, merge_qkv_for_head, convert_old_keys_to_new_keys, create_image **Declarations:** `get_siglip2_config` (L150), `get_siglip2_tokenizer` (L176), `get_siglip2_image_processor` (L195), `flatten_nested_dict` (L215), `split_encoderblock_layers` (L229), `merge_qkv_for_head` (L247), `convert_old_keys_to_new_keys` (L268), `create_image` (L291), `prepare_inputs` (L309), `convert_siglip2_checkpoint` (L336). |
| [`src/transformers/models/siglip2/image_processing_pil_siglip2.py`#L28](../../../../OSS/transformers/src/transformers/models/siglip2/image_processing_pil_siglip2.py#L28) | Image processor class for SigLIP2.; key declarations: convert_image_to_patches, pad_along_first_dim, Siglip2ImageProcessorKwargs, get_image_size_for_max_num_patches, Siglip2ImageProcessorPil **Declarations:** `convert_image_to_patches` (L28), `pad_along_first_dim` (L42), `Siglip2ImageProcessorKwargs` (L57), `get_image_size_for_max_num_patches` (L71), `Siglip2ImageProcessorPil` (L120). |
| [`src/transformers/models/siglip2/image_processing_siglip2.py`#L29](../../../../OSS/transformers/src/transformers/models/siglip2/image_processing_siglip2.py#L29) | Image processor class for SigLIP2.; key declarations: Siglip2ImageProcessorKwargs, get_image_size_for_max_num_patches, convert_image_to_patches, pad_along_first_dim, Siglip2ImageProcessor **Declarations:** `Siglip2ImageProcessorKwargs` (L29), `get_image_size_for_max_num_patches` (L42), `convert_image_to_patches` (L90), `pad_along_first_dim` (L104), `Siglip2ImageProcessor` (L121). |
| [`src/transformers/models/siglip2/modeling_siglip2.py`#L49](../../../../OSS/transformers/src/transformers/models/siglip2/modeling_siglip2.py#L49) | image_embeds (`torch.Tensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized with `with_projection=True`):
    The image embeddings obtained by applying the projection layer to the poole; key declarations: Siglip2VisionOutput, Siglip2TextOutput, Siglip2Output, Siglip2VisionEmbeddings, Siglip2TextEmbeddings, eager_attention_forward, Siglip2Attention, Siglip2MLP **Declarations:** `Siglip2VisionOutput` (L49), `Siglip2TextOutput` (L67), `Siglip2Output` (L81), `Siglip2VisionEmbeddings` (L113), `Siglip2TextEmbeddings` (L202), `eager_attention_forward` (L240), `Siglip2Attention` (L263), `Siglip2MLP` (L322), `Siglip2EncoderLayer` (L337), `Siglip2PreTrainedModel` (L372), `Siglip2Encoder` (L443), `Siglip2VisionModel` (L482) … 4 more top-level declarations. |
| [`src/transformers/models/siglip2/modular_siglip2.py`#L49](../../../../OSS/transformers/src/transformers/models/siglip2/modular_siglip2.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Siglip2Tokenizer` (L49), `Siglip2TextConfig` (L87), `Siglip2VisionConfig` (L93), `Siglip2Config` (L124), `Siglip2VisionOutput` (L128), `Siglip2TextOutput` (L132), `Siglip2Output` (L136), `Siglip2VisionEmbeddings` (L140), `Siglip2PreTrainedModel` (L229), `Siglip2VisionModel` (L234), `Siglip2TextModel` (L301), `Siglip2MultiheadAttentionPoolingHead` (L305) … 2 more top-level declarations. |
| [`src/transformers/models/siglip2/processing_siglip2.py`#L24](../../../../OSS/transformers/src/transformers/models/siglip2/processing_siglip2.py#L24) | Image/Text processor class for SigLIP2.; key declarations: Siglip2Processor **Declarations:** `Siglip2Processor` (L24). |
| [`src/transformers/models/siglip2/tokenization_siglip2.py`#L31](../../../../OSS/transformers/src/transformers/models/siglip2/tokenization_siglip2.py#L31) | Gemma tokenizer + SigLIP2 training default: lowercase normalization.; key declarations: Siglip2Tokenizer **Declarations:** `Siglip2Tokenizer` (L31). |
| [`tests/models/siglip2/__init__.py`](../../../../OSS/transformers/tests/models/siglip2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/siglip2/test_image_processing_siglip2.py`#L23](../../../../OSS/transformers/tests/models/siglip2/test_image_processing_siglip2.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Siglip2ImageProcessingTester` (L23), `Siglip2ImageProcessingTest` (L38). |
| [`tests/models/siglip2/test_modeling_siglip2.py`#L66](../../../../OSS/transformers/tests/models/siglip2/test_modeling_siglip2.py#L66) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Siglip2ModelTesterMixin` (L66), `Siglip2VisionModelTester` (L184), `Siglip2VisionModelTest` (L276), `Siglip2TextModelTester` (L344), `Siglip2TextModelTest` (L430), `Siglip2ModelTester` (L475), `Siglip2ModelTest` (L533), `Siglip2ForImageClassificationModelTester` (L628), `Siglip2ForImageClassificationModelTest` (L654), `prepare_images` (L694), `Siglip2ModelIntegrationTest` (L715). |
| [`tests/models/siglip2/test_tokenization_siglip2.py`#L23](../../../../OSS/transformers/tests/models/siglip2/test_tokenization_siglip2.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Siglip2TokenizerTest` (L23). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
