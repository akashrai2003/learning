# Vjepa2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vjepa2.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/vjepa2.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `V-JEPA 2` (L25), `Usage example` (L37), `V-JEPA 2 encoder outputs, same as calling `model.get_vision_features()`` (L61), `V-JEPA 2 predictor outputs` (L64), `Load model and video preprocessor` (L78), `To load a video, sample the number of frames according to the model.` (L84). |
| [`src/transformers/models/vjepa2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vjepa2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vjepa2/configuration_vjepa2.py`#L24](../../../../OSS/transformers/src/transformers/models/vjepa2/configuration_vjepa2.py#L24) | VJEPA 2 model configuration; key declarations: VJEPA2Config **Declarations:** `VJEPA2Config` (L24). |
| [`src/transformers/models/vjepa2/convert_vjepa2_classifier_to_hf.py`#L31](../../../../OSS/transformers/src/transformers/models/vjepa2/convert_vjepa2_classifier_to_hf.py#L31) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: get_video, get_id2label_mapping, split_qkv, convert_old_keys_to_new_keys, main **Declarations:** `get_video` (L31), `get_id2label_mapping` (L93), `split_qkv` (L105), `convert_old_keys_to_new_keys` (L124), `main` (L141). |
| [`src/transformers/models/vjepa2/convert_vjepa2_to_hf.py`#L51](../../../../OSS/transformers/src/transformers/models/vjepa2/convert_vjepa2_to_hf.py#L51) | Copy/paste/tweak model's weights to our VJEPA2 structure.; key declarations: get_vjepa2_config, convert_encoder_keys, convert_predictor_keys, prepare_img, upload_original_ckpts, convert_and_test_vjepa2_checkpoint **Declarations:** `get_vjepa2_config` (L51), `convert_encoder_keys` (L109), `convert_predictor_keys` (L146), `prepare_img` (L198), `upload_original_ckpts` (L205), `convert_and_test_vjepa2_checkpoint` (L224). |
| [`src/transformers/models/vjepa2/modeling_vjepa2.py`#L41](../../../../OSS/transformers/src/transformers/models/vjepa2/modeling_vjepa2.py#L41) | masked_hidden_state (`torch.Tensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*, returned when `context_mask` is provided which is applied on VJEPA2Encoder outputs):
    The masked hidden state of t; key declarations: VJEPA2WithMaskedInputPredictorOutput, VJEPA2WithMaskedInputModelOutput, VJEPA2PatchEmbeddings3D, VJEPA2Embeddings, eager_attention_forward, rotate_queries_or_keys, VJEPA2RopeAttention, VJEPA2MLP **Declarations:** `VJEPA2WithMaskedInputPredictorOutput` (L41), `VJEPA2WithMaskedInputModelOutput` (L63), `VJEPA2PatchEmbeddings3D` (L84), `VJEPA2Embeddings` (L119), `eager_attention_forward` (L154), `rotate_queries_or_keys` (L180), `VJEPA2RopeAttention` (L207), `VJEPA2MLP` (L332), `VJEPA2DropPath` (L349), `VJEPA2Layer` (L373), `VJEPA2Encoder` (L421), `apply_masks` (L464) … 10 more top-level declarations. |
| [`src/transformers/models/vjepa2/video_processing_vjepa2.py`#L23](../../../../OSS/transformers/src/transformers/models/vjepa2/video_processing_vjepa2.py#L23) | Fast Video processor class for VJEPA2.; key declarations: VJEPA2VideoProcessor **Declarations:** `VJEPA2VideoProcessor` (L23). |
| [`tests/models/vjepa2/__init__.py`](../../../../OSS/transformers/tests/models/vjepa2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vjepa2/test_modeling_vjepa2.py`#L54](../../../../OSS/transformers/tests/models/vjepa2/test_modeling_vjepa2.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VJEPA2ModelTester` (L54), `VJEPA2ModelTest` (L139), `prepare_img` (L188), `prepare_random_video` (L193), `VJEPA2ModelIntegrationTest` (L208). |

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
