# Videoprism model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/videoprism.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/videoprism.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VideoPrism` (L20), `Usage example` (L44), `when do_sample_frames=True, 16/8 frames will be sampled by default depending on the checkpoint size base/large.` (L63), `VideoPrism encoder outputs` (L69), `VideoPrismVisionConfig` (L75), `VideoPrismTextConfig` (L79). |
| [`src/transformers/models/videoprism/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/videoprism/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/videoprism/configuration_videoprism.py`#L30](../../../../OSS/transformers/src/transformers/models/videoprism/configuration_videoprism.py#L30) | num_frames (`int`, *optional*, defaults to 16):
    The number of frames in the input video.
tubelet_size (`List[int]`, *optional*, defaults to `[1, 18, 18]`):
    The size of the tubelet patch.
num_spatial_layers (`int`; key declarations: VideoPrismVisionConfig, VideoPrismTextConfig, VideoPrismConfig **Declarations:** `VideoPrismVisionConfig` (L30), `VideoPrismTextConfig` (L72), `VideoPrismConfig` (L105). |
| [`src/transformers/models/videoprism/convert_videoprism_weights_to_hf.py`#L224](../../../../OSS/transformers/src/transformers/models/videoprism/convert_videoprism_weights_to_hf.py#L224) | Reads and preprocesses a video.; key declarations: download_flax_weights, transform_block_params, transform_remaining_params, convert_params, read_and_preprocess_video, download_spiece_model, get_tokenizer, pad_and_stack **Declarations:** `download_flax_weights` (L224), `transform_block_params` (L231), `transform_remaining_params` (L262), `convert_params` (L290), `read_and_preprocess_video` (L355), `download_spiece_model` (L380), `get_tokenizer` (L397), `pad_and_stack` (L413), `ids_to_attention_mask` (L428), `load_model` (L432), `convert_videoprism_checkpoint` (L453), `main` (L547). |
| [`src/transformers/models/videoprism/modeling_videoprism.py`#L45](../../../../OSS/transformers/src/transformers/models/videoprism/modeling_videoprism.py#L45) | last_temporal_hidden_state (`torch.Tensor`, *optional*):
    The last hidden state of the temporal encoder, typically of shape
    `(batch_size * num_patches, num_frames, hidden_size)`.
last_spatial_hidden_state (`torch.; key declarations: BaseModelOutputWithSpatialAndTemporalStates, VideoPrismClipOutput, VideoPrismTubeletEmbeddings, VideoPrismSpatialEmbeddings, VideoPrismTemporalEmbeddings, create_sinusoidal_positions, VideoPrismTextEmbeddings, eager_attention_forward **Declarations:** `BaseModelOutputWithSpatialAndTemporalStates` (L45), `VideoPrismClipOutput` (L63), `VideoPrismTubeletEmbeddings` (L98), `VideoPrismSpatialEmbeddings` (L137), `VideoPrismTemporalEmbeddings` (L208), `create_sinusoidal_positions` (L271), `VideoPrismTextEmbeddings` (L277), `eager_attention_forward` (L312), `repeat_kv` (L346), `VideoPrismAttention` (L358), `VideoPrismLayerNorm` (L408), `VideoPrismMLP` (L416) … 9 more top-level declarations. |
| [`src/transformers/models/videoprism/modular_videoprism.py`#L56](../../../../OSS/transformers/src/transformers/models/videoprism/modular_videoprism.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VideoPrismVisionConfig` (L56), `VideoPrismTextConfig` (L95), `VideoPrismConfig` (L122), `VideoPrismTokenizer` (L143), `VideoPrismProcessor` (L178), `BaseModelOutputWithSpatialAndTemporalStates` (L199), `VideoPrismClipOutput` (L217), `VideoPrismTubeletEmbeddings` (L252), `VideoPrismSpatialEmbeddings` (L285), `VideoPrismTemporalEmbeddings` (L349), `VideoPrismTextEmbeddings` (L408), `VideoPrismAttention` (L443) … 9 more top-level declarations. |
| [`src/transformers/models/videoprism/processing_videoprism.py`#L28](../../../../OSS/transformers/src/transformers/models/videoprism/processing_videoprism.py#L28) | Python implementation/support module; key declarations: VideoPrismProcessor **Declarations:** `VideoPrismProcessor` (L28). |
| [`src/transformers/models/videoprism/tokenization_videoprism.py`#L33](../../../../OSS/transformers/src/transformers/models/videoprism/tokenization_videoprism.py#L33) | Constructs a VideoPrism tokenizer, which is essentially a T5 tokenizer without its postprocessor
(appending an EOS token at the end of the sequence).

This tokenizer inherits from [`T5Tokenizer`] which contains most of t; key declarations: VideoPrismTokenizer **Declarations:** `VideoPrismTokenizer` (L33). |
| [`tests/models/videoprism/__init__.py`](../../../../OSS/transformers/tests/models/videoprism/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/videoprism/test_modeling_videoprism.py`#L77](../../../../OSS/transformers/tests/models/videoprism/test_modeling_videoprism.py#L77) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoPrismModelTest` (L77), `VideoPrismVisionModelTester` (L91), `VideoPrismVisionModelTest` (L190), `VideoPrismTextModelTester` (L344), `VideoPrismTextModelTest` (L433), `VideoPrismClipModelTester` (L463), `VideoPrismClipModelTest` (L526), `VideoPrismForVideoClassificationModelTester` (L685), `VideoPrismForVideoClassificationTest` (L722), `prepare_tennis_frames` (L852), `prepare_texts` (L874), `get_vision_integration_expectations` (L881) … 3 more top-level declarations. |
| [`tests/models/videoprism/test_processing_videoprism.py`#L53](../../../../OSS/transformers/tests/models/videoprism/test_processing_videoprism.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `expected_tennis_pixel_slice` (L53), `VideoPrismProcessorTest` (L61). |
| [`tests/models/videoprism/test_tokenization_videoprism.py`#L39](../../../../OSS/transformers/tests/models/videoprism/test_tokenization_videoprism.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoPrismTokenizationTest` (L39). |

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
