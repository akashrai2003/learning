# Ultravbert model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/ultravbert.md`#L17](../../../../OSS/transformers/docs/source/en/model_doc/ultravbert.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"). **Headings:** `UltraVBert` (L17), `Overview` (L24), `Usage example` (L28), `UltraVBertConfig` (L72), `UltraVBertImageProcessor` (L76), `UltraVBertModel` (L81). |
| [`src/transformers/models/ultravbert/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/ultravbert/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/ultravbert/configuration_ultravbert.py`#L32](../../../../OSS/transformers/src/transformers/models/ultravbert/configuration_ultravbert.py#L32) | pixel_shuffle_factor (`int`, *optional*, defaults to 4):
    Side of the square of vision patches that the connector merges into one image token.
initializer_cutoff_factor (`float`, *optional*, defaults to 2.0):
    The ; key declarations: UltraVBertConfig **Declarations:** `UltraVBertConfig` (L32). |
| [`src/transformers/models/ultravbert/image_processing_ultravbert.py`#L42](../../../../OSS/transformers/src/transformers/models/ultravbert/image_processing_ultravbert.py#L42) | do_image_splitting (`bool`, *optional*, defaults to `True`):
    Whether to split the image into sub-images concatenated with the original image. They are split into patches
    such that each patch has a size of `max_im; key declarations: UltraVBertImageProcessorKwargs, _resize_output_size_rescale_to_max_len, _resize_output_size_scale_below_upper_bound, get_resize_output_image_size, get_max_height_width, get_num_channels, get_device_from_images, get_tile_grid **Declarations:** `UltraVBertImageProcessorKwargs` (L42), `_resize_output_size_rescale_to_max_len` (L66), `_resize_output_size_scale_below_upper_bound` (L103), `get_resize_output_image_size` (L134), `get_max_height_width` (L158), `get_num_channels` (L172), `get_device_from_images` (L183), `get_tile_grid` (L193), `get_capped_longest_edge` (L206), `UltraVBertImageProcessor` (L216). |
| [`src/transformers/models/ultravbert/modeling_ultravbert.py`#L48](../../../../OSS/transformers/src/transformers/models/ultravbert/modeling_ultravbert.py#L48) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `labels` is provided):
    Masked language modeling (MLM) loss.
logits (`torch.Tensor` of shape `(batch_size, sequence_length, config.vocab_size)`):
    Pre; key declarations: UltraVBertMaskedLMOutput, UltraVBertRMSNorm, UltraVBertConnector, UltraVBertPreTrainedModel, UltraVBertModel, UltraVBertPredictionHead, UltraVBertForMaskedLM, UltraVBertForSequenceClassification **Declarations:** `UltraVBertMaskedLMOutput` (L48), `UltraVBertRMSNorm` (L76), `UltraVBertConnector` (L96), `UltraVBertPreTrainedModel` (L138), `UltraVBertModel` (L185), `UltraVBertPredictionHead` (L343), `UltraVBertForMaskedLM` (L356), `UltraVBertForSequenceClassification` (L432), `UltraVBertForTokenClassification` (L533). |
| [`src/transformers/models/ultravbert/modular_ultravbert.py`#L56](../../../../OSS/transformers/src/transformers/models/ultravbert/modular_ultravbert.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `UltraVBertConfig` (L56), `get_tile_grid` (L78), `get_capped_longest_edge` (L91), `UltraVBertImageProcessorKwargs` (L100), `UltraVBertImageProcessor` (L117), `UltraVBertMaskedLMOutput` (L277), `UltraVBertRMSNorm` (L281), `UltraVBertConnector` (L285), `UltraVBertPreTrainedModel` (L297), `UltraVBertModel` (L302), `UltraVBertPredictionHead` (L315), `UltraVBertForMaskedLM` (L328) … 2 more top-level declarations. |
| [`tests/models/ultravbert/__init__.py`](../../../../OSS/transformers/tests/models/ultravbert/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/ultravbert/test_image_processing_ultravbert.py`#L31](../../../../OSS/transformers/tests/models/ultravbert/test_image_processing_ultravbert.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UltraVBertImageProcessingTester` (L31), `UltraVBertImageProcessingTest` (L50). |
| [`tests/models/ultravbert/test_modeling_ultravbert.py`#L38](../../../../OSS/transformers/tests/models/ultravbert/test_modeling_ultravbert.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UltraVBertModelTester` (L38), `UltraVBertModelTest` (L113), `UltraVBertIntegrationTest` (L170). |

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
