# Embedding Gemma2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/embedding_gemma2.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/embedding_gemma2.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `EmbeddingGemma2` (L22), `Overview` (L24), `Usage examples` (L37), `Text retrieval (`encode_query` / `encode_document`)` (L41), `encode_query and encode_document apply the "query" and "document" task prompts` (L62), `(1, 768) (2, 768)` (L66). |
| [`src/transformers/models/embedding_gemma2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/embedding_gemma2/configuration_embedding_gemma2.py`#L37](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/configuration_embedding_gemma2.py#L37) | sliding_window (`int`, *optional*, defaults to 512):
    Inclusive radius of the bidirectional sliding window: a `sliding_attention` layer attends to
    every position with `abs(q_idx - kv_idx) <= sliding_window`. It is; key declarations: EmbeddingGemma2TextConfig, EmbeddingGemma2Config **Declarations:** `EmbeddingGemma2TextConfig` (L37), `EmbeddingGemma2Config` (L139). |
| [`src/transformers/models/embedding_gemma2/convert_embedding_gemma2_weights.py`#L300](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/convert_embedding_gemma2_weights.py#L300) | Convert an EmbeddingGemma 2 Orbax checkpoint to a HF Transformers checkpoint.

The output directory is a SentenceTransformers model: alongside the usual
`config.json` / `model.safetensors` / tokenizer and processor files; key declarations: convert_audio_encoder_weights, convert_vision_encoder_weights, convert_transformer_weights, _restore_checkpoint, _round_to_dtype, _fuse_boundary_token_embeddings, convert, _build_tokenizer **Declarations:** `convert_audio_encoder_weights` (L300), `convert_vision_encoder_weights` (L458), `convert_transformer_weights` (L571), `_restore_checkpoint` (L687), `_round_to_dtype` (L722), `_fuse_boundary_token_embeddings` (L727), `convert` (L806), `_build_tokenizer` (L872), `_sync_token_ids` (L885), `_build_processor` (L918), `main` (L948). |
| [`src/transformers/models/embedding_gemma2/modeling_embedding_gemma2.py`#L54](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/modeling_embedding_gemma2.py#L54) | This module overrides nn.Embeddings' forward by multiplying with embeddings scale.; key declarations: EmbeddingGemma2RMSNorm, EmbeddingGemma2RotaryEmbedding, EmbeddingGemma2TextScaledWordEmbedding, EmbeddingGemma2MLP, EmbeddingGemma2TextPLE, EmbeddingGemma2TextPLEBlock, rotate_half, apply_rotary_pos_emb **Declarations:** `EmbeddingGemma2RMSNorm` (L54), `EmbeddingGemma2RotaryEmbedding` (L75), `EmbeddingGemma2TextScaledWordEmbedding` (L146), `EmbeddingGemma2MLP` (L160), `EmbeddingGemma2TextPLE` (L176), `EmbeddingGemma2TextPLEBlock` (L207), `rotate_half` (L234), `apply_rotary_pos_emb` (L242), `repeat_kv` (L267), `eager_attention_forward` (L279), `EmbeddingGemma2Attention` (L314), `EmbeddingGemma2EncoderLayer` (L396) … 6 more top-level declarations. |
| [`src/transformers/models/embedding_gemma2/modular_embedding_gemma2.py`#L76](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/modular_embedding_gemma2.py#L76) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EmbeddingGemma2TextConfig` (L76), `EmbeddingGemma2Config` (L178), `EmbeddingGemma2RMSNorm` (L218), `EmbeddingGemma2RotaryEmbedding` (L222), `EmbeddingGemma2TextScaledWordEmbedding` (L226), `EmbeddingGemma2MLP` (L230), `EmbeddingGemma2TextPLE` (L234), `EmbeddingGemma2TextPLEBlock` (L265), `EmbeddingGemma2Attention` (L293), `EmbeddingGemma2EncoderLayer` (L375), `EmbeddingGemma2PreTrainedModel` (L415), `EmbeddingGemma2TextModel` (L451) … 7 more top-level declarations. |
| [`src/transformers/models/embedding_gemma2/processing_embedding_gemma2.py`#L43](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/processing_embedding_gemma2.py#L43) | Image is resized to preserve aspect ratio so it fits within the patch budget.
Target dimensions are the largest that:
1) Produce at most `max_patches` patches when patchified with `patch_size`
2) Have height and width di; key declarations: get_aspect_ratio_preserving_size, EmbeddingGemma2Processor **Declarations:** `get_aspect_ratio_preserving_size` (L43), `EmbeddingGemma2Processor` (L98). |
| [`src/transformers/models/embedding_gemma2/video_processing_embedding_gemma2.py`#L52](../../../../OSS/transformers/src/transformers/models/embedding_gemma2/video_processing_embedding_gemma2.py#L52) | patch_size (`int`, *optional*):
    Size of each image patch in pixels.
max_soft_tokens (`int`, *optional*):
    Maximum number of soft (vision) tokens per video frame.
    Must be one of {70, 140, 280, 560, 1120}.
pooli; key declarations: EmbeddingGemma2VideoProcessorKwargs, get_aspect_ratio_preserving_size, convert_video_to_patches, pad_to_max_patches, EmbeddingGemma2VideoProcessor **Declarations:** `EmbeddingGemma2VideoProcessorKwargs` (L52), `get_aspect_ratio_preserving_size` (L90), `convert_video_to_patches` (L144), `pad_to_max_patches` (L160), `EmbeddingGemma2VideoProcessor` (L177). |
| [`tests/models/embedding_gemma2/__init__.py`](../../../../OSS/transformers/tests/models/embedding_gemma2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/embedding_gemma2/test_modeling_embedding_gemma2.py`#L58](../../../../OSS/transformers/tests/models/embedding_gemma2/test_modeling_embedding_gemma2.py#L58) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EmbeddingGemma2TextModelTester` (L58), `EmbeddingGemma2TextModelTest` (L140), `EmbeddingGemma2ModelTester` (L162), `EmbeddingGemma2ModelTest` (L285), `EmbeddingGemma2IntegrationTest` (L472). |
| [`tests/models/embedding_gemma2/test_processing_embedding_gemma2.py`#L33](../../../../OSS/transformers/tests/models/embedding_gemma2/test_processing_embedding_gemma2.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EmbeddingGemma2ProcessorTest` (L33). |
| [`tests/models/embedding_gemma2/test_video_processing_embedding_gemma2.py`#L33](../../../../OSS/transformers/tests/models/embedding_gemma2/test_video_processing_embedding_gemma2.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EmbeddingGemma2VideoProcessingTester` (L33), `EmbeddingGemma2VideoProcessingTest` (L101). |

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
